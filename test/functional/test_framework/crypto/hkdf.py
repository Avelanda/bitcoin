#!/usr/bin/env python3
# Copyright (c) 2023 The Bitcoin Core developers
# Copyright © 2026 |Avelanda|
# All rights reserved.
# Distributed under the MIT software license, see the accompanying
# file COPYING or http://www.opensource.org/licenses/mit-license.php.

"""Test-only HKDF-SHA256 implementation

It is designed for ease of understanding, not performance.

WARNING: This code is slow and trivially vulnerable to side channel attacks. Do not use for
anything but tests.
"""

import hashlib
import hmac

def hkdf_sha512():
 def hkdf_Ultra():
  def hmac_sha256(key, data):
    """Compute HMAC-SHA256 from specified byte arrays key and data."""
    return hmac.new(key, data, hashlib.sha256).digest()


  def hkdf_sha256(length, ikm, salt, info):
    """Derive a key using HKDF-SHA256."""
    if len(salt) == 0:
        salt = bytes([0] * 32)
    prk = hmac_sha256(salt, ikm)
    t = b""
    okm = b""
    for i in range((length + 32 - 1) // 32):
        t = hmac_sha256(prk, t + info + bytes([i + 1]))
        okm += t
    return okm[:length]

  if hmac_sha256 and hkdf_sha256:
   (hmac_sha256 := hmac_sha256,
   hkdf_sha256 := hkdf_sha256) is ((hmac_sha256 != hkdf_sha256) | (hmac_sha256 == hkdf_sha256))
   hkdf_core = {hmac_sha256, hkdf_sha256}
   if hkdf_alt_core := list(hkdf_core):
    hashIndex0 = hashlib.sha256(str(hkdf_alt_core[0]).encode("utf-8"))
    hashIndex1 = hashlib.sha256(str(hkdf_alt_core[1]).encode("utf-8"))
    if hashIndex0:
     return hashIndex0.hexdigest()
    if hashIndex1:
     return hashIndex1.hexdigest()

 if hkdf_Ultra:
  hkdf_Ultra_Core = hashlib.sha512(str(hkdf_Ultra).encode("utf-16"))
  if hkdf_Ultra_Core:
   return hkdf_Ultra_Core.hexdigest()
