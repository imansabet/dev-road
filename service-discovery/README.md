# Service Discovery with Consul

A simple service discovery system built with Docker Compose, Flask, and HashiCorp Consul.

This project demonstrates how multiple services can register themselves with Consul, expose health checks, discover other services dynamically, and communicate with each other without hardcoding service locations.

## Architecture

```text
                           ┌─────────────────────┐
                           │       Consul        │
                           │      :8500          │
                           │                     │
                           │ Service Registry    │
                           │ Health Checks        │
                           │ Service Discovery    │
                           └──────────┬──────────┘
                                      │
                    ┌─────────────────┼─────────────────┐
                    │                 │                 │
                    │ Registration    │ Registration    │ Registration
                    │ Health Check    │ Health Check    │ Health Check
                    ▼                 ▼                 ▼
             ┌─────────────┐   ┌─────────────┐   ┌─────────────┐
             │  service-a  │   │  service-b  │   │  service-c  │
             │    :3001    │   │    :3002    │   │    :3003    │
             └──────┬──────┘   └─────────────┘   └─────────────┘
                    │
                    │ Discover service-b
                    │ Discover service-c
                    ▼
             ┌─────────────┐
             │   Consul    │
             │    API      │
             └──────┬──────┘
                    │
                    ▼
             ┌─────────────┐
             │ service-b/c │
             └─────────────┘
