# Changelog

All notable changes to this project will be documented in this file. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Knowledge brought up to date with Vidzy Player release 1.1.0 and the sessions change (checked against the live product, 24 December 2026): 76 reviewed answers (39 before) and 20 public pages (16 before).
- New: A/B tests, playlists and course options, captions and chapters, live preview, keyboard, speed and resume, CTA "Hide after", "Same Tab" and UTM tags, popup discount codes and closing, lead form looks, lead webhooks, new-lead emails, deleting leads and preview leads, Excel and PDF exports, measured watch time, retention, unique viewers, sites and devices, the embed code and search engine data, the dashboard layout, duplicate, tags, the sample video, sign-up, password reset and signing out other devices.
- Corrected: analytics are measured now (no longer estimated), player skins are gone, CTAs can open in the same tab, leads can go to a webhook, and plan answers point to the pricing page instead of quoting limits. Limits added from the code: autoplay is always muted, loop may not restart YouTube videos, Full View doesn't change the player's size, a password guards only the Vidzy player and is asked again after a reload, the PDF export leaves out characters outside plain English, and the dashboard's totals count all time.
- Brought up to date with the player release of 26 December 2026: 88 reviewed answers. Control bar skins are back (this replaces "player skins are gone" above), with a bar colour, one more fill (Glossy) and single parts to change; the first click on an Autoplay video turns the sound on; image overlays can stay until the sound is on; deleting a library image asks first, and videos keep the image; a chapter's name shows where there is room for it.
- Corrected on the same day: lead forms at second 0, when the email preview GIF is remade and that the old one is then deleted, that YouTube's own captions are offered from the start, that the embed code scales with the page since 22 December (not the 14th), that courses have no checkout, and ten answers that opened with "Yes" or "No" although that was wrong for one of their questions.
- Evaluation set grown from 26 to 68 questions; the subtitles question now expects the captions answer.

## [0.1.0] - 2026-09-27

### Added

- Retrieval-first RAG pipeline using LangChain retrieval and persistent Chroma storage.
- Local Sentence Transformers embeddings with no external embedding API requirement.
- Reviewed canonical Q&A responses for LLM-free public chat.
- Optional, explicitly enabled generative mode with retrieval fallback.
- FastAPI search, chat, health, and compiled-frontend serving.
- React, Vite, and TypeScript web interface.
- Physically separate public and internal Chroma collections with API-key-protected internal search.
- Retrieval evaluation dataset, metrics runner, and documented baseline.
- Idempotent knowledge ingestion and public knowledge validation tooling.
- PM2 and Nginx deployment examples and production runbook.
- Public-release privacy controls and optional archive audit utility.

[Unreleased]: https://github.com/hussnainsheikh/vidzy-rag/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/hussnainsheikh/vidzy-rag/releases/tag/v0.1.0
