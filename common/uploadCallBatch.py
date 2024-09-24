# -*-coding:utf-8 -*-
# __author__:"Will"

from common import bizCommon
import time

access_key = '5d1073f7bcb9680001bda504'
secret = 'fcc6fda439ef1d95857c6e2a3bb42f3d749b796d'
token = businessCommon.getOpenApiToken(access_key, secret)

dt_host = 'https://dealtape-nightly.rcrai.com'

businessCommon.uploadCallBatch(dt_host, token,10 )