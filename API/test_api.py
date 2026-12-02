import email
import time

from playwright.sync_api import Playwright



'''def test_get(playwright:Playwright):
    request=playwright.request.new_context()
    url='https://automationexercise.com/api/productsList'
    ans=request.get(url)
    assert ans.status==200
    print(ans.status)
    data=ans.json()
    product_data=data['products'][0]
    print(product_data)
    assert product_data['id']>0
    category=product_data['category']['usertype']['usertype']
    assert category in ['Men','Women']

def test_get(playwright:Playwright):
    request=playwright.request.new_context()
    ans=request.get('https://automationexercise.com/api/brandsList')
    print(ans.status)
    assert ans.status==200
    data=ans.json()
    print(data)
    inside_brand=data['brands'][0]
    brand_name=inside_brand['brand']
    print(brand_name)
    assert brand_name in ['Polo']'''

def test_post(playwright:Playwright):
    request = playwright.request.new_context()
    url='https://automationexercise.com/api/deleteAccount'
    email='johndoe2026@gmail.com'
    respone=request.delete(url,form=
    {
        "email": email,
        "password": "John@12345",
    })
    print("detail", respone.status)
    print('text',respone.text())
    url1='https://automationexercise.com/api/getUserDetailByEmail'
    respone1= request.get(url1,params={'email':email})
    print(respone1.json())






