# Deployment Guide

Simple deployment options for your Personal Budget Tracker.

## Option 1: Local Development (Recommended for Testing)

**Cost:** Free
**Complexity:** Easy
**Setup Time:** 2 minutes

```bash
./deploy.sh start
```

Access at:
- Frontend: http://localhost:3000
- Backend: http://localhost:8000

## Option 2: Cheap VPS (Recommended for Personal Use)

**Cost:** $4-6/month (Hetzner, DigitalOcean, Linode)
**Complexity:** Easy
**Setup Time:** 15 minutes

### Steps:

1. Get a VPS (recommended: Hetzner Cloud CX11 - €4.51/month)

2. SSH into your VPS:
```bash
ssh root@your-vps-ip
```

3. Install Docker:
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh
```

4. Copy your app:
```bash
# On your local machine
scp -r um-personal-budget root@your-vps-ip:/root/
```

5. Start the app:
```bash
# On VPS
cd /root/um-personal-budget
./deploy.sh start
```

6. Access your app at `http://your-vps-ip:3000`

### Optional: Add a domain and HTTPS

1. Point your domain to your VPS IP

2. Install nginx and certbot:
```bash
apt update
apt install nginx certbot python3-certbot-nginx -y
```

3. Create nginx config (`/etc/nginx/sites-available/budget`):
```nginx
server {
    server_name budget.yourdomain.com;

    location / {
        proxy_pass http://localhost:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

4. Enable site and get SSL:
```bash
ln -s /etc/nginx/sites-available/budget /etc/nginx/sites-enabled/
nginx -t
systemctl reload nginx
certbot --nginx -d budget.yourdomain.com
```

Done! Access at `https://budget.yourdomain.com`

## Option 3: Fly.io (Free Tier Available)

**Cost:** Free for small apps
**Complexity:** Easy
**Setup Time:** 10 minutes

### Backend Deployment:

```bash
cd backend
fly launch --name budget-api
fly deploy
```

### Frontend Deployment:

1. Update `frontend/Dockerfile` to set API URL as build arg:
```dockerfile
ARG VITE_API_URL
ENV VITE_API_URL=$VITE_API_URL
```

2. Deploy:
```bash
cd frontend
fly launch --name budget-app
fly deploy --build-arg VITE_API_URL=https://budget-api.fly.dev
```

### Add Persistent Storage:

```bash
fly volumes create budget_data --size 1 --app budget-api
```

## Option 4: Railway.app

**Cost:** $5/month (includes $5 credit)
**Complexity:** Very Easy
**Setup Time:** 5 minutes

1. Push your code to GitHub
2. Go to https://railway.app
3. Click "New Project" → "Deploy from GitHub"
4. Select your repository
5. Railway auto-detects Docker configuration
6. Done!

## Option 5: Coolify (Self-Hosted PaaS)

**Cost:** VPS cost only
**Complexity:** Medium
**Setup Time:** 30 minutes

If you want your own Heroku/Railway:

1. Get a VPS (minimum 2GB RAM)
2. Install Coolify: https://coolify.io/docs/installation
3. Connect your Git repository
4. Deploy with one click

## Comparison Table

| Option | Cost/Month | Complexity | Best For |
|--------|-----------|------------|----------|
| Local Docker | Free | Easy | Testing, development |
| VPS (Hetzner) | $4-6 | Easy | Best value, full control |
| Fly.io | Free-$5 | Easy | Quick deployment, free tier |
| Railway | $5 | Very Easy | Simplest deployment |
| Coolify | VPS cost | Medium | Self-hosted PaaS |

## Recommended Setup for Personal Use

**For most users:** Option 2 (Cheap VPS)

Why:
- Full control over your data
- No platform lock-in
- Cheapest long-term option
- Learn valuable DevOps skills
- Can host other apps on same VPS

### Budget-Friendly VPS Providers:

1. **Hetzner Cloud** - €4.51/month (CX11: 2GB RAM, 20GB SSD)
   - Best value in Europe
   - Excellent performance

2. **DigitalOcean** - $6/month (Basic Droplet: 1GB RAM, 25GB SSD)
   - Easy to use
   - Good documentation

3. **Linode** - $5/month (Nanode: 1GB RAM, 25GB SSD)
   - Reliable
   - Good support

4. **Vultr** - $5/month (1GB RAM, 25GB SSD)
   - Many datacenter locations

## Backup Strategy

Regardless of deployment option, backup your database regularly:

```bash
# Automated daily backup (add to crontab)
0 2 * * * cd /root/um-personal-budget && tar -czf backup-$(date +\%Y\%m\%d).tar.gz data/

# Keep only last 30 days
0 3 * * * find /root/um-personal-budget/backup-*.tar.gz -mtime +30 -delete
```

Or use a simple script:

```bash
#!/bin/bash
# backup.sh
cd /root/um-personal-budget
tar -czf "backup-$(date +%Y%m%d-%H%M%S).tar.gz" data/
find . -name "backup-*.tar.gz" -mtime +30 -delete
```

## Security Checklist

- [ ] Change default ports if needed
- [ ] Set up firewall (ufw enable)
- [ ] Keep system updated (apt update && apt upgrade)
- [ ] Use SSH keys instead of passwords
- [ ] Enable HTTPS with Let's Encrypt
- [ ] Regular database backups
- [ ] Monitor disk space

## Monitoring (Optional)

Simple uptime monitoring:
- https://uptimerobot.com (free, 50 monitors)
- https://healthchecks.io (free, open source)

## Questions?

For deployment issues:
1. Check `./deploy.sh logs`
2. Verify ports are open: `netstat -tulpn`
3. Check Docker status: `docker ps`
4. View container logs: `docker logs budget-backend`

For VPS setup:
- DigitalOcean has excellent tutorials
- Hetzner has good docs
- Ask in r/selfhosted on Reddit
