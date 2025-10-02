
import requests
import pytest


HEADERS= {
    "Content-Type":"application/json",
    "x-api-key":"reqres-free-v1"
}

def test_get_users():
    res=requests.get("https://dogapi.dog/api/v2/breeds")
    assert res.status_code ==200,"wrong status"
    # assert res.headers["Content-Type"]=="application/json;charset=utf-8","Wrong Content"
