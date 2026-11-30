package com.nuvio.app.core.network

import okhttp3.Dns
import java.net.Inet4Address
import java.net.InetAddress

/**
 * Reorders DNS results to prefer IPv4 first. This avoids broken IPv6 routes on some
 * mobile networks where the IPv6 connection stalls until the connect timeout fires
 * (seen as "2606:4700::... after 60000ms: isConnected failed: ETIMEDOUT").
 */
class IPv4FirstDns(private val delegate: Dns = Dns.SYSTEM) : Dns {
    override fun lookup(hostname: String): List<InetAddress> {
        val addresses = delegate.lookup(hostname)
        if (addresses.size <= 1) return addresses
        val ipv4 = addresses.filterIsInstance<Inet4Address>()
        val ipv6 = addresses.filterNot { it is Inet4Address }
        return if (ipv4.isEmpty()) addresses else ipv4 + ipv6
    }
}