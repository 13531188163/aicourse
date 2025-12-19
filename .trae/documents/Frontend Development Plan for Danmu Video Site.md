# Next.js Frontend Development Plan

## 1. Project Configuration
- **Tech Stack**: Next.js 16 (App Router), React 19, Tailwind CSS 4, TypeScript.
- **Dependencies**: 
  - `axios`: For HTTP requests.
  - `lucide-react`: For icons.
  - `clsx`, `tailwind-merge`: For dynamic class names.
  - `date-fns`: For date formatting.
  - `react-player`: For simplified video playback (or use native `<video>` tag with custom controls for Danmu).

## 2. API Proxy Strategy
- Implement **Next.js API Routes** as a proxy layer to forward requests to the Python backend (`http://localhost:8000`).
- **Path**: `app/api/[...path]/route.ts` will catch all `/api/*` requests.
- **Middleware**: Forward `Authorization` headers to the backend to handle authentication.

## 3. Directory Structure
```
/aiweb
  /app
    /api/[...path]/route.ts  # API Proxy
    /login/page.tsx          # Login Page
    /register/page.tsx       # Register Page
    /video/[id]/page.tsx     # Video Detail (Player + Danmu + Comments)
    /upload/page.tsx         # Video Upload Page (Logged in)
    /my-videos/page.tsx      # User Video Management
    /page.tsx                # Home Page (Video List)
    /layout.tsx              # Main Layout (Navbar)
  /components
    /ui/                     # Basic UI components (Button, Input, Card)
    /layout/                 # Navbar, Footer
    /video/                  # VideoPlayer, DanmuLayer, VideoCard
    /comment/                # CommentList, CommentForm
  /lib
    api.ts                   # Axios instance
    utils.ts                 # Helpers
  /types
    index.ts                 # TypeScript interfaces (Video, Danmu, User)
```

## 4. Feature Implementation Steps
1.  **Setup & Infrastructure**: 
    - Install dependencies.
    - Create API Proxy.
    - Define TypeScript types based on `api.md`.
2.  **Authentication Module**:
    - Implement Login/Register pages.
    - Handle Token storage (using Cookies/LocalStorage) and Auth state.
3.  **Video Listing (Home)**:
    - Fetch video list from `/api/videos`.
    - Implement Grid layout and Pagination.
4.  **Video Player & Danmu**:
    - Implement Video Player.
    - Implement Danmu Rendering (Canvas overlay).
    - Fetch/Send Danmu via `/api/danmus`.
5.  **Interactions**:
    - Comment section (List, Post, Reply).
    - Like/Dislike functionality.
6.  **User Center**:
    - Upload Video (handling URL or File upload).
    - Manage My Videos (Edit/Delete).

## 5. Backend Alignment
- **Upload Endpoint**: Will use `/api/admin/video/upload` as it matches the backend code (despite `api.md` saying `/api/video/upload`).
- **Auth**: Will attach `Authorization: Bearer <token>` to all authenticated requests.

Ready to proceed with Step 1: Configuration & Infrastructure?