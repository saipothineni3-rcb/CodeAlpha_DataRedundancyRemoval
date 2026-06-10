## GitHub Copilot Chat

- Extension: 0.51.2 (prod)
- VS Code: 1.123.2 (3c631b164c239e7aeaaae7c626b46c527b361af2)
- OS: win32 10.0.26200 x64
- GitHub Account: saipothineni3-rcb

## Network

User Settings:
```json
  "http.systemCertificatesNode": true,
  "github.copilot.advanced.debug.useElectronFetcher": true,
  "github.copilot.advanced.debug.useNodeFetcher": false,
  "github.copilot.advanced.debug.useNodeFetchFetcher": true
```

Connecting to https://api.github.com:
- DNS ipv4 Lookup: 20.207.73.85 (38 ms)
- DNS ipv6 Lookup: Error (61 ms): getaddrinfo ENOTFOUND api.github.com
- Proxy URL: None (20 ms)
- Electron fetch (configured): HTTP 200 (251 ms)
- Node.js https: HTTP 200 (914 ms)
- Node.js fetch: HTTP 200 (432 ms)

Connecting to https://api.individual.githubcopilot.com/_ping:
- DNS ipv4 Lookup: 140.82.114.21 (40 ms)
- DNS ipv6 Lookup: Error (20 ms): getaddrinfo ENOTFOUND api.individual.githubcopilot.com
- Proxy URL: None (11 ms)
- Electron fetch (configured): HTTP 200 (452 ms)
- Node.js https: HTTP 200 (1183 ms)
- Node.js fetch: HTTP 200 (1387 ms)

Connecting to https://proxy.individual.githubcopilot.com/_ping:
- DNS ipv4 Lookup: 4.225.11.192 (8 ms)
- DNS ipv6 Lookup: Error (4 ms): getaddrinfo ENOTFOUND proxy.individual.githubcopilot.com
- Proxy URL: None (36 ms)
- Electron fetch (configured): HTTP 200 (289 ms)
- Node.js https: HTTP 200 (805 ms)
- Node.js fetch: 