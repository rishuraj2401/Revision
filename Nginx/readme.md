# Option 1: Nginx as Reverse Proxy

# You put Nginx in front, configure URL path → backend service mapping:

server {
    listen 80;
    server_name example.com;

    location /cart/ {
        proxy_pass http://127.0.0.1:8001/;
    }

    location /payment/ {
        proxy_pass http://127.0.0.1:8002/;
    }
}


# Option 2: Subdomains

# Instead of path-based routing, you can use subdomains:

server {
    listen 80;
    server_name cart.example.com;
    location / {
        proxy_pass http://127.0.0.1:8001;
    }
}

server {
    listen 80;
    server_name payment.example.com;
    location / {
        proxy_pass http://127.0.0.1:8002;
    }
}
