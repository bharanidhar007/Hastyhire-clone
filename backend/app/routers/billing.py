
from fastapi import APIRouter, HTTPException, Request, Depends
from pydantic import BaseModel
import os, stripe, json
from ..db import get_db
from sqlalchemy.orm import Session
from .. import models
router = APIRouter()
stripe.api_key = os.getenv('STRIPE_SECRET_KEY','')
PRICE_PRO = os.getenv('STRIPE_PRICE_PRO','price_pro_placeholder')
PRICE_BASIC = os.getenv('STRIPE_PRICE_BASIC','price_basic_placeholder')
SUCCESS_URL = os.getenv('STRIPE_SUCCESS_URL','http://localhost:3000/pricing/success')
CANCEL_URL = os.getenv('STRIPE_CANCEL_URL','http://localhost:3000/pricing/cancel')
class CheckoutReq(BaseModel):
    user_email: str
    plan: str = 'pro'
@router.post('/create-checkout-session')
def create_checkout(req: CheckoutReq, db: Session = Depends(get_db)):
    # Create or retrieve Stripe Customer by email
    try:
        customers = stripe.Customer.list(email=req.user_email, limit=1).data
    except Exception:
        customers = []
    if customers:
        customer = customers[0]
    else:
        customer = stripe.Customer.create(email=req.user_email)
    price = PRICE_PRO if req.plan=='pro' else PRICE_BASIC
    try:
        session = stripe.checkout.Session.create(
            customer=customer.id,
            success_url=SUCCESS_URL + '?session_id={CHECKOUT_SESSION_ID}',
            cancel_url=CANCEL_URL,
            payment_method_types=['card'],
            mode='subscription',
            line_items=[{'price': price, 'quantity': 1}]
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    # persist mapping (or update)
    bc = db.query(models.BillingCustomer).filter(models.BillingCustomer.user_email==req.user_email).first()
    if not bc:
        bc = models.BillingCustomer(user_email=req.user_email, stripe_customer_id=customer.id, plan=req.plan, price_id=price)
        db.add(bc); db.commit(); db.refresh(bc)
    else:
        bc.stripe_customer_id = customer.id
        bc.plan = req.plan
        bc.price_id = price
        db.commit()
    return {'checkout_url': session.url, 'session_id': session.id}
@router.post('/webhook')
async def stripe_webhook(request: Request, db: Session = Depends(get_db)):
    payload = await request.body()
    sig_header = request.headers.get('stripe-signature','')
    webhook_secret = os.getenv('STRIPE_WEBHOOK_SECRET','')
    event = None
    try:
        if webhook_secret:
            event = stripe.Webhook.construct_event(payload, sig_header, webhook_secret)
        else:
            event = json.loads(payload)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f'Webhook error: {e}')
    etype = event.get('type') if isinstance(event, dict) else getattr(event,'type',None)
    data = event.get('data') if isinstance(event, dict) else getattr(event,'data',None)
    obj = data.get('object') if data else None
    if etype == 'checkout.session.completed' or (isinstance(event, dict) and event.get('type')=='checkout.session.completed'):
        session = obj or {}
        customer_id = session.get('customer')
        subscription_id = session.get('subscription')
        # find BillingCustomer by stripe_customer_id
        bc = db.query(models.BillingCustomer).filter(models.BillingCustomer.stripe_customer_id==customer_id).first()
        if not bc:
            # fallback: by email in session
            email = session.get('customer_details', {}).get('email') if isinstance(session, dict) else None
            if email:
                bc = db.query(models.BillingCustomer).filter(models.BillingCustomer.user_email==email).first()
        if bc:
            bc.stripe_subscription_id = subscription_id or bc.stripe_subscription_id
            db.commit()
    return {'status':'received'}
@router.post('/simulate-webhook')
def simulate_webhook(event_type: str, session_id: str = None, customer_id: str = None, subscription_id: str = None, db: Session = Depends(get_db)):
    payload = {
        'id': 'evt_local_simulated',
        'object': 'event',
        'type': event_type,
        'data': {'object': {
            'id': session_id or 'cs_test_simulated',
            'object': 'checkout.session',
            'customer': customer_id or 'cus_test_simulated',
            'subscription': subscription_id or 'sub_test_simulated',
            'customer_details': {'email': 'sim@example.com'}
        }}
    }
    event = payload
    session = event['data']['object']
    cust = session.get('customer')
    sub = session.get('subscription')
    bc = db.query(models.BillingCustomer).filter(models.BillingCustomer.stripe_customer_id==cust).first()
    if not bc:
        bc = db.query(models.BillingCustomer).filter(models.BillingCustomer.user_email=='sim@example.com').first()
    if bc:
        bc.stripe_subscription_id = sub
        db.commit()
        return {'status':'simulated','updated': bc.user_email, 'subscription': sub}
    return {'status':'simulated','note':'no matching billing customer found'}
