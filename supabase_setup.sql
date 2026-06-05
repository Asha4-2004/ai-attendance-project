-- Run this once in Supabase SQL Editor.
-- It creates the tables used by the SnapClass Streamlit app.

create table if not exists public.teachers (
    teacher_id bigint generated always as identity primary key,
    username text not null unique,
    password text not null,
    name text not null,
    created_at timestamptz not null default now()
);

create table if not exists public.students (
    student_id bigint generated always as identity primary key,
    name text not null,
    face_embedding jsonb,
    voice_embedding jsonb,
    created_at timestamptz not null default now()
);

create table if not exists public.subjects (
    subject_id bigint generated always as identity primary key,
    subject_code text not null unique,
    name text not null,
    section text not null,
    teacher_id bigint not null references public.teachers(teacher_id) on delete cascade,
    created_at timestamptz not null default now()
);

create table if not exists public.subject_students (
    id bigint generated always as identity primary key,
    student_id bigint not null references public.students(student_id) on delete cascade,
    subject_id bigint not null references public.subjects(subject_id) on delete cascade,
    created_at timestamptz not null default now(),
    unique (student_id, subject_id)
);

create table if not exists public.attendance_logs (
    attendance_id bigint generated always as identity primary key,
    student_id bigint not null references public.students(student_id) on delete cascade,
    subject_id bigint not null references public.subjects(subject_id) on delete cascade,
    timestamp timestamptz not null,
    is_present boolean not null default false,
    created_at timestamptz not null default now()
);

create index if not exists idx_subjects_teacher_id
    on public.subjects(teacher_id);

create index if not exists idx_subject_students_student_id
    on public.subject_students(student_id);

create index if not exists idx_subject_students_subject_id
    on public.subject_students(subject_id);

create index if not exists idx_attendance_logs_student_id
    on public.attendance_logs(student_id);

create index if not exists idx_attendance_logs_subject_id
    on public.attendance_logs(subject_id);

-- Keep these tables open for this student project while using the anon key.
-- If you enable Row Level Security later, add proper policies before running the app.
alter table public.teachers disable row level security;
alter table public.students disable row level security;
alter table public.subjects disable row level security;
alter table public.subject_students disable row level security;
alter table public.attendance_logs disable row level security;
