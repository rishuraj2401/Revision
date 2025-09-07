# Consistence hashing for load balancing.

# Message Queue

Great question 🚀 — **consistent hashing** is one of those key ideas you’ll run into in system design (used in load balancing, caching, distributed DBs). Let’s break it down step by step.

---

# 🔑 What is Consistent Hashing?

Normally in **load balancing**, we might do:

* **Round Robin** → requests go to servers in rotation.
* **Random** → pick a random server.
* **Hash-based** (e.g., `hash(user_id) % N`) → same user always goes to the same server.

But… when **N (number of servers) changes**, hash-based balancing breaks.

👉 Example:

* 3 servers (N=3), `user_123 → hash % 3 = server 2`.
* If we add/remove a server (N=4), almost **all users are re-mapped**. That means massive cache misses or session loss.

✅ **Consistent hashing solves this problem.**

---

# ⚙️ How Consistent Hashing Works

1. Imagine a **hash ring** (values from `0` to `2^32-1`).
2. Both **servers** and **keys (users/requests)** are hashed into this ring.
3. Each key is assigned to the **nearest server clockwise** on the ring.
4. When servers are added/removed, only a **fraction of keys** are re-mapped instead of all.

---

# 🛠 Example 1: Without Consistent Hashing (Naive Hashing)

```
Servers = [S1, S2, S3]
hash(user_id) % 3

user_1 → S1
user_2 → S2
user_3 → S3
```

Now add **S4**:

```
hash(user_id) % 4
user_1 → S2   (changed!)
user_2 → S3   (changed!)
user_3 → S0   (changed!)
```

❌ Almost every user is reassigned.

---

# 🛠 Example 2: With Consistent Hashing (Better)

```
Hash Ring: 0 ------------------ 2^32-1
Servers placed on ring: S1, S2, S3
```

* `hash(user_1)` lands between S1 and S2 → assigned to S2.
* `hash(user_2)` lands between S2 and S3 → assigned to S3.
* `hash(user_3)` lands before S1 → assigned to S1.

Now add **S4**:

* Only keys that fall **between S3 and S4** get reassigned.
* ✅ Minimal movement of keys.

---

# 📦 Real-world Use Cases

### 1. **CDNs / Caches**

* Akamai, Cloudflare, Memcached, Redis Clusters.
* If you add/remove cache servers, consistent hashing ensures **most cached objects remain available**.

### 2. **Distributed Databases**

* Cassandra, DynamoDB, Riak use consistent hashing to partition data.
* Adding a new DB node only steals a small portion of the hash space.

### 3. **Load Balancers**

* NGINX, Envoy, API Gateway can use **consistent-hash load balancing**.
* Example: `hash(client_ip)` ensures same client always hits same backend → good for **session stickiness**.

---

# ⚡ Cases in Load Balancing

### Case A: Session Stickiness

Flipkart wants user’s cart always handled by the same server.

* Use `consistent-hash(user_id)` → always routes to the same backend.
* If a new server is added, only some users move, not all.

### Case B: Cache Servers

* Cache cluster has 10 Redis servers.
* If one server fails, only 1/10 of keys get remapped, others still hit cache.
* ✅ Saves from cache stampede.

### Case C: API Gateway

* Kong/NGINX consistent-hash load balancing:

```nginx
upstream backend {
    hash $request_uri consistent;
    server backend1.example.com;
    server backend2.example.com;
    server backend3.example.com;
}
```

* Ensures same request URI always goes to the same backend.

---

✅ **In short**:

* Consistent hashing = minimal disruption when servers change.
* Used in caches, databases, CDNs, and load balancers.

---

Do you want me to **draw a hash ring diagram** (showing servers and how users get assigned) so it’s easier to visualize?
