# expensive-tracker

## Environment configuration

Copy `.env.example` to `.env` for local development and set a unique `SECRET_KEY`.
The `.env` file is ignored by Git. Set `SECRET_KEY`, `DEBUG`, and comma-separated
`ALLOWED_HOSTS` as environment variables in your deployment environment; deployment
environment variables take precedence over values in `.env`.
