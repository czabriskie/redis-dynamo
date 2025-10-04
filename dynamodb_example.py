import boto3


class DynamoDBClient:
    def __init__(self, table_name='ExampleTable', region_name='us-east-1'):
        self.dynamodb = boto3.resource('dynamodb', region_name=region_name)
        self.table = self.dynamodb.Table(table_name)

    def set_item(self, key, value):
        self.table.put_item(
            Item={
                'PrimaryKey': key,
                'Attribute': value
            }
        )

    def get_item(self, key):
        response = self.table.get_item(
            Key={
                'PrimaryKey': key
            }
        )
        return response.get('Item')

    def create_table(self, table_name='ExampleTable'):
        """
        Create a DynamoDB table with a simple primary key
        """
        try:
            table = self.dynamodb.create_table(
                TableName=table_name,
                KeySchema=[
                    {
                        'AttributeName': 'PrimaryKey',
                        'KeyType': 'HASH'  # Partition key
                    }
                ],
                AttributeDefinitions=[
                    {
                        'AttributeName': 'PrimaryKey',
                        'AttributeType': 'S'  # String
                    }
                ],
                BillingMode='PAY_PER_REQUEST'  # On-demand billing
            )
        
            # Wait for the table to be created
            table.wait_until_exists()
            print(f"Table '{table_name}' created successfully!")

            self.table = table
        
        except self.dynamodb.meta.client.exceptions.ResourceInUseException:
            print(f"Table '{table_name}' already exists.")
            return self.dynamodb.Table(table_name)
        except Exception as e:
            print(f"Error creating table: {e}")
            return None

if __name__ == "__main__":
    client = DynamoDBClient()
    
    # Create the table if it doesn't exist
    created_table = client.create_table('ExampleTable')
    
    if created_table:
        # Use the created table
        table = created_table
        
        # Now perform operations
        client.set_item('example_key', 'example_value')
        item = client.get_item('example_key')
        print(f'The item for "example_key" is: {item}')
    else:
        print("Failed to create table. Check your AWS credentials and permissions.")