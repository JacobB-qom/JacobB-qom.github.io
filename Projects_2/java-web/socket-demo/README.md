# Socket Demo — TCP Client/Server

A demonstration of Java TCP socket programming with a simple client/server pair.

## Files

| File | Description |
|---|---|
| `TCPServer.java` | TCP server that listens for connections and handles messages |
| `TCPClient.java` | TCP client that connects to the server and sends messages |

## Running

Compile both files:

```bash
javac TCPServer.java TCPClient.java
```

In one terminal, start the server:

```bash
java TCPServer
```

In a second terminal, run the client:

```bash
java TCPClient
```

## Requirements

- Java 11+
