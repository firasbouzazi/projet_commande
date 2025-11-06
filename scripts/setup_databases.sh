#!/bin/bash
# Setup databases with sample data

echo "🗄️  Setting up databases with sample data..."

# Wait for databases to be ready
echo "Waiting for databases to start..."
sleep 5

# Setup PostgreSQL
echo "Setting up PostgreSQL..."
docker exec -i $(docker-compose ps -q postgres) psql -U demo_user -d demo_db < data/sample_schemas/postgres_schema.sql

if [ $? -eq 0 ]; then
    echo "✅ PostgreSQL setup complete"
else
    echo "❌ PostgreSQL setup failed"
fi

# Setup MySQL
echo "Setting up MySQL..."
docker exec -i $(docker-compose ps -q mysql) mysql -u demo_user -pdemo_pass demo_db < data/sample_schemas/mysql_schema.sql

if [ $? -eq 0 ]; then
    echo "✅ MySQL setup complete"
else
    echo "❌ MySQL setup failed"
fi

echo ""
echo "📊 Database Summary:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "PostgreSQL (demo_db):"
echo "  - customers: Customer information (10 records)"
echo "  - customer_segments: Customer segmentation data"
echo ""
echo "MySQL (demo_db):"
echo "  - orders: Order transactions (12 records)"
echo "  - order_items: Order line items (14 records)"
echo "  - products: Product catalog (10 records)"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Example queries to try:"
echo "  - 'Show total revenue by region in 2023'"
echo "  - 'List premium customers and their order counts'"
echo "  - 'What are the top selling products by category?'"
echo "  - 'Compare customer lifetime value across regions'"
