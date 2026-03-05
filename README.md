# Real-Time Website Traffic Analytics

A comprehensive real-time web traffic analytics platform that processes and visualizes website log data using a modern data engineering stack.

## Description

This project implements a complete data pipeline for analyzing website traffic in real-time. It ingests web server logs, processes them through a streaming architecture, and displays interactive visualizations on a live dashboard. The system demonstrates the integration of multiple big data technologies to provide instant insights into website performance metrics.

### Key Features

- **Real-time Data Processing**: Stream processing with Apache Spark for instant analytics
- **Message Queue**: Apache Kafka for reliable data ingestion
- **Search & Analytics**: Elasticsearch for fast querying and aggregations
- **REST API**: FastAPI backend for serving processed data
- **Interactive Dashboard**: Next.js/React dashboard with auto-refreshing charts
- **Containerized**: Fully containerized with Docker for easy deployment

### Architecture

```
Web Logs (CSV) → Producer → Kafka → Spark Streaming → Elasticsearch → FastAPI → Dashboard
                                                            ↓
                                                         Kibana
```

### Technologies Used

- **Apache Kafka**: Message streaming platform
- **Apache Spark**: Distributed stream processing
- **Elasticsearch**: Search and analytics engine
- **Kibana**: Data visualization (optional)
- **FastAPI**: Modern Python web framework
- **Next.js**: React framework for the dashboard
- **Docker & Docker Compose**: Containerization

## Prerequisites

Before running this project, ensure you have:

- **Docker** (version 20.10 or higher)
- **Docker Compose** (version 2.0 or higher)
- **Node.js** (version 20.9.0 or higher) - for the dashboard
- **npm** or **yarn** - for managing Node.js packages

## How to Run

### Step 1: Start Backend Services

Navigate to the docker directory and start all backend services:

```bash
cd docker
docker-compose up --build
```

This will start the following services:

- **Zookeeper** (port 2181)
- **Kafka** (port 9092)
- **Spark Master** (ports 7077, 8080)
- **Spark Workers** (2 instances)
- **Spark Streaming** (processing job)
- **Elasticsearch** (port 9200)
- **Kibana** (port 5601)
- **FastAPI Backend** (port 8000)
- **Log Producer** (sends data to Kafka)

Wait for all services to start (approximately 2-3 minutes).

### Step 2: Start the Dashboard

Open a new terminal window and navigate to the dashboard directory:

```bash
cd dashboard
npm install
npm run dev
```

The dashboard will be available at: **http://localhost:3000**

## Accessing Services

Once everything is running, you can access:

- **Dashboard**: http://localhost:3000 - Interactive real-time analytics dashboard
- **FastAPI Backend**: http://localhost:8000 - REST API (see `/docs` for API documentation)
- **Spark Master UI**: http://localhost:8080 - Monitor Spark jobs
- **Elasticsearch**: http://localhost:9200 - Direct access to Elasticsearch
- **Kibana**: http://localhost:5601 - Elasticsearch data visualization

## API Endpoints

The FastAPI backend provides the following endpoints:

- `GET /` - Health check
- `GET /top-pages` - Top visited pages
- `GET /status-codes` - HTTP status code distribution
- `GET /top-ips` - Top IP addresses by traffic
- `GET /traffic-rate` - Traffic over time
- `GET /live-traffic` - Real-time traffic metrics

## Dashboard Features

The dashboard displays:

1. **Live Traffic Counter**: Shows requests per second with auto-refresh
2. **Traffic Over Time**: Line chart showing traffic patterns
3. **Top Pages**: Bar chart of most visited URLs
4. **Status Codes**: Pie chart of HTTP response codes
5. **Top IP Traffic**: Bar chart of most active IP addresses

All charts update automatically every 3 seconds without page refresh.

## Stopping the Services

To stop all services:

```bash
# Stop backend services
cd docker
docker-compose down

# Stop dashboard (Ctrl+C in the terminal running npm)
```

To stop and remove all data:

```bash
cd docker
docker-compose down -v
```

## Troubleshooting

### Kafka Connection Issues

If the producer fails to connect to Kafka, wait a few more seconds as Kafka takes time to initialize.

### Node.js Version

If you encounter Node.js version errors, use Node.js 20.9.0 or higher. You can use `nvm` to manage Node versions:

```bash
nvm install 20
nvm use 20
```

### Docker Memory

Ensure Docker has at least 4GB of RAM allocated for optimal performance.

### Port Conflicts

If ports are already in use, modify the port mappings in `docker/docker-compose.yml`.

## Project Structure

```
.
├── backend/          # FastAPI REST API
├── dashboard/        # Next.js frontend
├── dataset/          # Sample web logs data
├── docker/           # Docker Compose configuration
├── producer/         # Kafka producer for log ingestion
└── spark/            # Spark streaming job
```

## License

This project is for educational purposes.

## Contributors

Built as part of Website Traffic Analytics coursework.
