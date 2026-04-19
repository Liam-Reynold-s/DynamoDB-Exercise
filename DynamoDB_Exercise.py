with open("netflix_titles.csv", 'r') as f:
    lines = f.readlines()

table_name = 'Shows'

attributes = [
    {
        'AttributeName':'show_id',
        'AttributeType':'S'
    },
    {
        'AttributeName':'release_year',
        'AttributeType':'N'
    }
]


key_schema = [
    {
        'AttributeName':'show_id',
        'KeyType':'HASH'
    },
    {
        'AttributeName':'release_year',
        'KeyType':'RANGE'
    }
]

provisioned_throughput = {
    'ReadCapacityUnits':10,
    'WriteCapacityUnits':10
}

attributes.append({'AttributeName':'country', 'AttributeType':'S'})

print(attributes)


import boto3

client = boto3.client('dynamodb', region_name='eu-west-2')
response = client.create_table(TableName=table_name,
                              AttributeDefinitions=attributes,
                              KeySchema=key_schema,
                              ProvisionedThroughput=provisioned_throughput,
                              GlobalSecondaryIndexes=[
                                  {
                                      'IndexName':'idx1',
                                      'KeySchema':[
                                          {
                                              'AttributeName':'country',
                                              'KeyType':'HASH'
                                          }
                                      ],
                                      'Projection':{
                                          'ProjectionType':'ALL',
                                      },
                                      'ProvisionedThroughput':{
                                          'ReadCapacityUnits':10,
                                          'WriteCapacityUnits':10
                                      }
                                  }
                                  
                              ]
                              )