create schema if not exists envite;

create table if not exists envite.accounts (
    id text primary key,
    password text not null,
    name text not null
);

create table if not exists envite.locations (
    id text primary key,
    lat text not null,
    long text not null
);

create table if not exists envite.events (
    id text primary key,
    event_password text,
    organiser_password text,
    title text not null,
    description text not null,
    location_id text not null references envite.locations (id)
);

create table if not exists envite.event_organisers (
    event_id text not null references envite.events (id) on delete cascade,
    account_id text not null references envite.accounts (id) on delete cascade,
    primary key (event_id, account_id)
);

create table if not exists envite.event_invited (
    event_id text not null references envite.events (id) on delete cascade,
    account_id text not null references envite.accounts (id) on delete cascade,
    primary key (event_id, account_id)
);

create table if not exists envite.event_attending (
    event_id text not null references envite.events (id) on delete cascade,
    account_id text not null references envite.accounts (id) on delete cascade,
    primary key (event_id, account_id)
);

create table if not exists envite.event_not_attending (
    event_id text not null references envite.events (id) on delete cascade,
    account_id text not null references envite.accounts (id) on delete cascade,
    primary key (event_id, account_id)
);
