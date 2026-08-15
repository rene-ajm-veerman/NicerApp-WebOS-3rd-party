<?php
// composer require guzzlehttp/guzzle
require dirname(__FILE__).'/vendor/autoload.php';

use GuzzleHttp\Client;

$client = new Client();

// Example: Upload image and get caption
function getImageCaption(string $imagePath, string $apiUrl = 'https://127.0.1.0:8000/caption')
{
    try {
        $response = $client->post($apiUrl, [
            'multipart' => [
                [
                    'name'     => 'file',
                    'contents' => fopen($imagePath, 'r'),
                    'filename' => basename($imagePath)
                ]
            ]
        ]);

        $data = json_decode($response->getBody(), true);
        return $data['caption'] ?? 'Error: No caption returned';
    } catch (Exception $e) {
        return 'Error: ' . $e->getMessage();
    }
}
 
// Usage
$in = $_GET;
var_dump ($in);
$caption = getImageCaption($in['img']);
echo $caption;
?>
