import json


def lambda_handler(event, context):
    """
    AWS Lambda handler function.
    
    Args:
        event: The event data passed to the function
        context: The runtime information of the Lambda function
        
    Returns:
        dict: Response object with statusCode and body
    """
    try:
        # TODO: Implement your email processing logic here
        print(f"Received event: {json.dumps(event)}")
        
        # Example response
        return {
            'statusCode': 200,
            'body': json.dumps({
                'message': 'Email processed successfully',
                'event': event
            })
        }
    except Exception as e:
        print(f"Error processing email: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({
                'error': str(e)
            })
        }

