# Redis and DynamoDB Database Examples

This project demonstrates basic operations with two popular database technologies used in cloud computing:
- **Redis**: In-memory data structure store, used as a database, cache, and message broker
- **DynamoDB**: Amazon's fully managed NoSQL database service

## Project Structure

```
redis_dynamo/
├── redis-example.py      # Redis operations with TTL (Time-To-Live)
├── dynamodb_example.py   # DynamoDB table creation and CRUD operations
├── requirements.txt      # Python dependencies
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## Features

### Redis Example (`redis-example.py`)
- Connect to a local Redis instance
- Set key-value pairs with TTL (Time-To-Live) expiration
- Retrieve values and demonstrate TTL behavior
- Handle expired keys gracefully

### DynamoDB Example (`dynamodb_example.py`)
- Object-oriented DynamoDB client class
- Create DynamoDB tables programmatically
- Perform basic CRUD operations (Create, Read)
- Error handling for existing tables
- Uses pay-per-request billing mode for cost efficiency

## Prerequisites

### For Redis
- Redis server installed and running locally
- Default configuration: `localhost:6379`

### For DynamoDB
- AWS account with DynamoDB access
- AWS credentials configured via one of:
  - AWS CLI (`aws configure`)
  - Environment variables (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`)
  - IAM roles (if running on EC2)
- Required IAM permissions:
  - `dynamodb:CreateTable`
  - `dynamodb:PutItem`
  - `dynamodb:GetItem`

## Installation

1. **Clone or download this project**
   ```bash
   cd /path/to/redis_dynamo
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install redis boto3
   # Or update requirements.txt and run:
   # pip install -r requirements.txt
   ```

4. **Set up Redis** (for redis-example.py)
   ```bash
   # On Ubuntu/Debian
   sudo apt update
   sudo apt install redis-server
   sudo systemctl start redis-server
   
   # On macOS with Homebrew
   brew install redis
   brew services start redis
   
   # On Windows, download from: https://redis.io/download
   ```

5. **Configure AWS credentials** (for dynamodb_example.py)
   ```bash
   aws configure
   # Enter your AWS Access Key ID, Secret Access Key, and region
   ```

## Usage

### Running Redis Example

```bash
python redis-example.py
```

**Expected Output:**
```
The value for "example_key" is: example_value
After TTL expiration, the value for "example_key" is: None
```

This demonstrates:
- Setting a key with 5-second TTL
- Retrieving the value immediately
- Waiting for expiration and showing the key no longer exists

### Running DynamoDB Example

```bash
python dynamodb_example.py
```

**Expected Output:**
```
Table 'ExampleTable' created successfully!
The item for "example_key" is: {'PrimaryKey': 'example_key', 'Attribute': 'example_value'}
```

This demonstrates:
- Creating a DynamoDB table if it doesn't exist
- Storing an item in the table
- Retrieving the item back

## Configuration

### Redis Configuration
- **Host**: `localhost` (default)
- **Port**: `6379` (default)
- **Database**: `0` (default)
- **TTL**: `5` seconds (configurable)

### DynamoDB Configuration
- **Region**: `us-east-1` (default, configurable in class constructor)
- **Table Name**: `ExampleTable` (configurable)
- **Billing Mode**: Pay-per-request (on-demand)
- **Primary Key**: `PrimaryKey` (String type)

## Code Examples

### Redis Operations
```python
import redis

redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)

# Set with TTL
redis_client.set('key', 'value', ex=300)  # Expires in 5 minutes

# Get value
value = redis_client.get('key')
if value:
    print(value.decode('utf-8'))
```

### DynamoDB Operations
```python
import boto3

# Create client
client = DynamoDBClient(table_name='MyTable', region_name='us-west-2')

# Create table
client.create_table('MyTable')

# Store item
client.set_item('user123', 'John Doe')

# Retrieve item
item = client.get_item('user123')
```

## Troubleshooting

### Redis Issues
- **Connection refused**: Ensure Redis server is running (`redis-server`)
- **Module not found**: Install redis package (`pip install redis`)

### DynamoDB Issues
- **Access denied**: Check AWS credentials and IAM permissions
- **Region errors**: Verify the region name is correct
- **Table already exists**: The code handles this gracefully
- **Billing concerns**: Uses pay-per-request mode to avoid unexpected charges

## Learning Objectives

This project demonstrates:
- **Redis**: Caching strategies, TTL management, key-value operations
- **DynamoDB**: NoSQL database design, AWS SDK usage, table management
- **Cloud databases**: Comparison between in-memory and persistent storage
- **Error handling**: Graceful degradation and exception management
- **Best practices**: Connection management, resource cleanup

## Next Steps

Consider extending this project with:
- Redis pub/sub messaging
- DynamoDB secondary indexes
- Connection pooling
- Configuration management
- Unit tests
- Docker containerization
- Monitoring and logging

## Resources

- [Redis Documentation](https://redis.io/documentation)
- [AWS DynamoDB Documentation](https://docs.aws.amazon.com/dynamodb/)
- [Boto3 DynamoDB Guide](https://boto3.amazonaws.com/v1/documentation/api/latest/guide/dynamodb.html)
- [Redis Python Client](https://redis-py.readthedocs.io/)

## License

This project is for educational purposes as part of a Cloud Computing course.
