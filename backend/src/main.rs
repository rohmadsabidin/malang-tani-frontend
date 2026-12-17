
use axum::{
    extract::State,
    http::{header, HeaderValue, Method, StatusCode},
    routing::get,
    Json,
    Router,
};

use serde::Serialize;
use sqlx::{FromRow, PgPool};
use tower_http::cors::CorsLayer;

#[derive(Debug, Serialize, FromRow)]
struct Category {
    id: i32,
    name: String,
    slug: String,
}

#[derive(Serialize)]
struct CategoryResponse {
    success: bool,
    data: Vec<Category>,
}

async fn get_categories(
    State(pool): State<PgPool>,
) -> Result<Json<CategoryResponse>, StatusCode> {

    let categories = sqlx::query_as::<_, Category>(
        "SELECT id, name, slug FROM categories ORDER BY id ASC"
    )
    .fetch_all(&pool)
    .await
    .map_err(|error| {
        eprintln!("Database error: {}", error);
        StatusCode::INTERNAL_SERVER_ERROR
    })?;

    Ok(Json(CategoryResponse {
        success: true,
        data: categories,
    }))
}

#[tokio::main]
async fn main() {
    dotenvy::dotenv().ok();

    let database_url = std::env::var("DATABASE_URL")
        .expect("DATABASE_URL belum ditemukan");

    // Koneksi Neon PostgreSQL
    let pool = PgPool::connect(&database_url)
        .await
        .expect("Gagal menghubungkan Neon PostgreSQL");

    println!("Neon PostgreSQL connected!");

    // CORS untuk development lokal Next.js
    let cors = CorsLayer::new()
        .allow_origin(
            "http://localhost:3000"
                .parse::<HeaderValue>()
                .unwrap()
        )
        .allow_methods([Method::GET])
        .allow_headers([header::CONTENT_TYPE]);

    // Routing API
    let app = Router::new()
        .route("/api/categories", get(get_categories))
        .with_state(pool)
        .layer(cors);

    let listener = tokio::net::TcpListener::bind(
        "127.0.0.1:8080"
    )
    .await
    .unwrap();

    println!("Rust API running at http://localhost:8080");

    axum::serve(listener, app)
        .await
        .unwrap();
}
