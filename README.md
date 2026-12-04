# BD2-TPE

Benchmark of a shopping cart stored in PostgreSQL versus Redis. Final project for Bases de Datos 2 at ITBA, second
semester of 2020. The scripts generate fake users, products and cart entries, load them into both databases and time
inserts (one thread, 100 threads, and degradation as the cart grows) and five read queries.

Status: finished coursework, not maintained.

## Requirements

- Python 3.10 or newer (CI runs 3.12)
- Docker, to run PostgreSQL and Redis
- `psql`, to load the users and products

All the commands below are meant to be run from the root of the project.

## Start Docker Images

### Postgres
Pull the image:
```
docker pull postgres
```

Start the container:
```
docker run --name mypostgres -e POSTGRES_PASSWORD=password -p 5432:5432 -d postgres
```

The username is `postgres`, the password is `password` and the database is `postgres`

Stop the container:
```
docker stop mypostgres
```

Start the container:
```
docker start mypostgres
```

### Redis
Pull the image:
```
docker pull redis
```

Start the container:
```
docker run --name myredis -p 6379:6379 -d redis
```

Stop the container:
```
docker stop myredis
```

Start the container:
```
docker start myredis
```

## Install Modules
Using `pip`, we install the pinned dependencies:
```
pip3 install -r requirements.txt
```

## Test Connections
Once both containers are running, run the `connection_test_docker.py` script, this script will try to connect to both databases and inform if the connections are successful or not:
```
python3 ./tests/connection_test_docker.py
```

## Generating Information
The `data/` folder already has the generated CSV files used for the results (1,000,000 users, 100,000 products and
1,000,000 cart entries). To generate new ones, the following scripts can be used:
```
python3 ./generators/data_generator.py -u 1000000 -p 100000
```
Where **-u** indicates the amount of users to generate, and **-p** indicates the amount of products to generate.

To generate the information for the carts, we run:
```
python3 ./generators/cart_generator.py -c 1000000 -u 1000000 -p 100000
```
Where **-c** indicates the amount of cart entries to generate, **-u** indicates the amount of users available, and **-p** indicates the amount of products available.

## Preloading Users and Products
To load the information that needs to exist in Postgres (having already generated the CSV files), we start the Postgres docker container:
```
docker start mypostgres
```

We copy the CSV files into the container, along with the *setup.sql* file:
```
docker cp data/products.csv mypostgres:/products.csv
docker cp data/users.csv mypostgres:/users.csv
docker cp setup.sql mypostgres:/setup.sql
```

From the host, we can connect to Postgres in order to execute the SQL file:
```
psql -h localhost -p 5432 -U postgres
```

Once inside the Postgres terminal, we run:
```
\i setup.sql
```

## Running the Project
In order to run the queries and tests, both containers need to be up and running as instructed before.

To run the queries and tests there are several options:
 1. Speed test 1: Inserting 1 million products in the cart using 1 thread
```
python3 ./main.py -q 1
```
 2. Speed test 2: Inserting 1 million products in the cart using 100 threads (10000 from each thread)
```
python3 ./main.py -q 2
```
 3. Speed test 3: Degradation
```
python3 ./main.py -q 3
```
 4. Queries test
```
python3 ./main.py -q 4
```

`python3 ./main.py -g` only loads `data/carts.csv` into both databases, without timing anything.

All the database settings can be changed with arguments (`python3 ./main.py -h` lists them): `-ph`, `-pp`, `-pd`,
`-pU` and `-pP` for the Postgres host, port, database, user and password, and `-rh`, `-rp` and `-rd` for the Redis
host, port and database. The defaults match the Docker commands above.

During the running of the tests, the times will be printed out to the standard output, in seconds.

**NOTE**: The database insertions may take several hours.

## Tests
With both containers running:
```
python3 -m unittest discover -s ./tests -p "*_test.py"
```
The query tests read the connection settings from `PG_HOST`, `PG_PORT`, `PG_DB`, `PG_USER`, `PG_PASS`, `REDIS_HOST`,
`REDIS_PORT` and `REDIS_DB`, and fall back to the Docker defaults. They drop and recreate the tables in the Postgres
database and flush Redis, so don't point them at data you want to keep.

## Project Structure
 - `main.py`: benchmark entry point
 - `utils/`: argument parsing, Postgres and Redis connections, insertion thread
 - `generators/`: fake data generators
 - `data/`: generated CSV files
 - `setup.sql`: Postgres schema and import of users and products
 - `tests/`: unit tests for the arguments and the queries, and a connection check

## Authors
This is a Final Project for Bases de Datos 2, in the second semester of 2020:
 - Gonzalo Hirsch ([@GonzaloHirsch](https://github.com/GonzaloHirsch))
 - Agustín Roca ([@AgustinRoca](https://github.com/AgustinRoca))
 - Nicolás Britos ([@nicobritos](https://github.com/nicobritos))
 
## Resources
 - [Results](https://docs.google.com/spreadsheets/d/1Yyr_KQhfXO7h96Mle9TbPJxaFhV-GWrd9TCkY8an-Nc/edit?usp=sharing)
 - [Presentation](https://docs.google.com/document/d/1REf2UbTHONCoQsxj5i1AesFYFbdq-3GdqU-RUi9tSj4/edit?usp=sharing)

## License

This repository has no license: the code belongs to the whole team and none was chosen.
