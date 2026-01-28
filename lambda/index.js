exports.handler = async (event) => {
    console.log('Event:', JSON.stringify(event, null, 2));
    
    const response = {
        statusCode: 200,
        headers: {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        body: JSON.stringify({
            message: '¡Hola Mundo!',
            timestamp: new Date().toISOString(),
            path: event.rawPath || event.path,
            method: event.requestContext?.http?.method || event.httpMethod
        })
    };
    
    return response;
};
