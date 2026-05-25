package com.example.forestrysurvey.data.network

import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.net.DatagramPacket
import java.net.DatagramSocket
import java.net.InetAddress
import java.net.NetworkInterface
import java.util.Collections

object BackendDiscovery {
    private const val discoveryPort = 19008
    private const val discoveryToken = "FORESTRY_SURVEY_DISCOVER"
    private val apiUrlPattern = Regex("""https?://[^\s]+/api/""")

    suspend fun discoverApiBaseUrl(timeoutMillis: Int = 1_800): String? = withContext(Dispatchers.IO) {
        runCatching {
            DatagramSocket().use { socket ->
                socket.broadcast = true
                socket.soTimeout = timeoutMillis
                val payload = discoveryToken.toByteArray(Charsets.UTF_8)
                broadcastTargets().forEach { address ->
                    val packet = DatagramPacket(payload, payload.size, address, discoveryPort)
                    runCatching { socket.send(packet) }
                }

                val deadline = System.currentTimeMillis() + timeoutMillis
                val buffer = ByteArray(512)
                while (System.currentTimeMillis() < deadline) {
                    val response = DatagramPacket(buffer, buffer.size)
                    runCatching {
                        socket.receive(response)
                        val text = String(response.data, 0, response.length, Charsets.UTF_8)
                        apiUrlPattern.find(text)?.value
                    }.getOrNull()?.let { return@withContext it }
                }
                null
            }
        }.getOrNull()
    }

    private fun broadcastTargets(): Set<InetAddress> {
        val targets = linkedSetOf(InetAddress.getByName("255.255.255.255"))
        runCatching {
            Collections.list(NetworkInterface.getNetworkInterfaces()).forEach { networkInterface ->
                if (!networkInterface.isUp || networkInterface.isLoopback) return@forEach
                networkInterface.interfaceAddresses.forEach { address ->
                    address.broadcast?.let(targets::add)
                }
            }
        }
        return targets
    }
}
