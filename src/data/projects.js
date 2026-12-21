const developerDocs = 'https://app.braidenmiller.com/about/developer';

export const projects = [
  {
    id: 'platform-app-lab',
    title: 'Platform App Lab',
    badge: 'Personal project / self-hosted platform',
    description: 'A working application and engineering guide for event-sourced workflows, APIs, administration, and safe releases.',
    guideLink: { label: 'Developer guide', href: `${developerDocs}/overview` },
    liveUrl: 'https://app.braidenmiller.com/',
    accent: 'primary',
    exampleLink: { label: 'See one feature end to end', href: `${developerDocs}/walkthroughs/media-removal` },
    capabilitiesTitle: 'What it demonstrates',
    capabilities: [
      'Business changes recorded as events, with separate views for screens and queries.',
      'Permissions, media workflows, and administration behind documented APIs.',
      'Request tracing, metrics, and health checks for diagnosing problems.',
    ],
    deliveryEvidenceTitle: 'Delivery and tradeoffs',
    deliveryEvidence: [
      'Specs and design decisions connect requirements to code, API contracts, and tests.',
      'Reusable agent skills and repository rules keep AI-assisted work consistent and reviewable.',
      'CI/CD ties immutable images to a reviewed commit, deployment checks, and recovery.',
      'Ports/adapters adoption is partial; cross-module boundary debt is documented. The Developer guide records each integration’s scope and activation limits.',
    ],
    detailsLabel: 'How Platform App Lab is built and tested',
    evidenceLinks: [
      { label: 'Axon and CQRS', href: `${developerDocs}/axon-cqrs` },
      { label: 'API contracts', href: `${developerDocs}/api-contracts` },
      { label: 'Ports and adapters', href: `${developerDocs}/ports-adapters` },
      { label: 'Observability', href: `${developerDocs}/observability` },
      { label: 'AI-assisted delivery', href: `${developerDocs}/delivery` },
    ],
    technologies: ['Kotlin', 'Spring Boot', 'Axon', 'PostgreSQL', 'React', 'TypeScript', 'Docker', 'GitHub Actions'],
  },
  {
    id: 'media-transfer',
    title: 'Media Transfer',
    badge: 'Application within Platform App Lab',
    description: 'A photo and video app inside Platform App Lab. Share a collection, accept guest contributions, and download original files.',
    guideLink: { label: 'Media guide', href: `${developerDocs}/media-lifecycle` },
    liveUrl: 'https://app.braidenmiller.com/media',
    accent: 'secondary',
    capabilitiesTitle: 'What you can try',
    capabilities: [
      'Resumable batch uploads with progress and retry controls.',
      'Collection permissions, original downloads, and video playback.',
      'Retention and storage limits for managing uploaded files.',
    ],
    deliveryEvidenceTitle: 'Verification and limits',
    deliveryEvidence: [
      'API, integration, and browser regression tests cover upload and download workflows.',
      'Storage adapters support local and S3-compatible storage; telemetry separates transfer time from request latency.',
      'Native iPhone Share / Save to Photos still requires physical-device acceptance; browser automation alone does not prove it.',
    ],
    detailsLabel: 'How Media Transfer is built and tested',
    evidenceLinks: [
      { label: 'Media lifecycle', href: `${developerDocs}/media-lifecycle` },
      { label: 'Storage boundaries', href: `${developerDocs}/ports-adapters` },
    ],
    technologies: ['Kotlin', 'Spring Boot', 'Axon', 'Uppy / TUS', 'ffmpeg', 'Local + S3 storage', 'Playwright'],
  },
];
