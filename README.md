# MiniDFS: Fault-Tolerant Distributed File Storage System

MiniDFS is a  distributed systems project inspired by Google Drive and HDFS.

The system stores file metadata in MongoDB and stores actual file chunks on distributed storage nodes.

## Phase 1 Completed

Implemented:

- Master Server using FastAPI
- Storage Node Server using FastAPI
- MongoDB connection using Motor
- Basic health check APIs
- Initial project folder structure

## Tech Stack

- Python
- FastAPI
- MongoDB
- Motor
- REST APIs
- Docker Compose

## Current Architecture

Client
  |
  v
Master Server
  |
  v
MongoDB

Storage Node is currently running independently.
In later phases, Master will communicate with Storage Nodes.

## Run MongoDB

```bash
docker-compose up -d



---

## Phase 1: Foundation Setup

In Phase 1, the project initializes the distributed architecture by creating separate Master and Storage Node services.

The Master Server connects to MongoDB using Motor and exposes a health-check API to verify database connectivity.

The Storage Node Server starts as an independent service and prepares a local disk folder where file chunks will be stored in later phases.

This phase demonstrates the foundation of a distributed system using independent services, REST APIs, and metadata persistence.