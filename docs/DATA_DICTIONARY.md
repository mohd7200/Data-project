# Data Dictionary

Column-level reference for the processed Star Schema tables and summary CSVs under `data/processed/`.

## `fact_tracks.csv` (10,000 rows)
| Column | Type | Notes |
| --- | --- | --- |
| `track_key` | integer | Surrogate primary key |
| `track_id` | string | Unique Spotify-style track identifier |
| `track_name` | string | Cleaned track title |
| `album_id`, `album_name` | string | Album identifier and title |
| `artist_key` | integer (FK) | References `dim_artist.artist_key` |
| `genre_key` | integer (FK) | References `dim_genre.genre_key` |
| `date_key` | integer (FK) | `YYYYMMDD` or `-1` (Unknown sentinel) |
| `date_quality_flag` | string | `Exact`, `Month_Only`, `Year_Only`, `Missing_Date`, `Invalid_Date` |
| `release_year` | integer/null | `2015`-`2025` for dated rows, null when `date_key = -1` |
| `streams` | integer | Positive total stream count |
| `popularity` | integer | Bounded `[0, 100]` |
| `popularity_tier` | string | `Viral Hit (80-100)`, `Mainstream (60-79)`, `Rising (40-59)`, `Niche (<40)` |
| `danceability`, `energy`, `valence`, `acousticness`, `instrumentalness`, `liveness`, `speechiness` | float | Normalized audio features in `[0, 1]` |
| `tempo` | float | Beats per minute (BPM) |
| `loudness` | float | Decibels relative to full scale (dB) |
| `duration_ms`, `duration_sec`, `duration_min` | numeric | Track duration in milliseconds, seconds, and minutes |
| `explicit` | integer | `0` (clean) or `1` (explicit) |
| `playlist_adds` | integer | Playlist inclusion count |

## `dim_artist.csv` (60 rows)
| Column | Type | Notes |
| --- | --- | --- |
| `artist_key` | integer (PK) | Surrogate artist key |
| `artist_id` | string (UK) | Source artist identifier |
| `artist_name` | string | Artist display name |
| `artist_country` | string | Country code |
| `primary_genre` | string | Artist's primary genre |

## `dim_genre.csv` (8 rows)
| Column | Type | Notes |
| --- | --- | --- |
| `genre_key` | integer (PK) | Surrogate genre key (`1`-`8`) |
| `genre_name` | string (UK) | Canonical genre label |

## `dim_date.csv`
| Column | Type | Notes |
| --- | --- | --- |
| `date_key` | integer (PK) | `YYYYMMDD` or `-1` for missing/invalid dates |
| `release_date` | date/null | ISO date string |
| `release_year`, `release_month` | integer/null | Calendar year and month |
| `release_quarter`, `month_name`, `release_decade` | string/null | Reporting rollups |

## Summary CSVs
- **`genre_summary.csv` (8 rows):** `genre_rank`, `genre_key`, `genre`, `track_count`, `total_streams`, `avg_streams`, `avg_popularity`, audio averages, `explicit_share_pct`, `stream_share_pct` (sums to `100.0%`).
- **`yearly_feature_trends.csv` (11 rows, 2015–2025):** `release_year`, `track_count` (sums to `9,960` dated tracks), `total_streams`, `avg_popularity`, and yearly audio-feature averages.
- **`feature_popularity_correlations.csv` (10 rows):** `feature`, `pearson_r`, `pearson_p_value`, `spearman_rho`, `spearman_p_value`, `direction`, `strength`.
