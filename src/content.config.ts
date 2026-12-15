import { defineCollection, z } from 'astro:content';

const stories = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    // seoTitle drives ONLY the <title>/search snippet. The on-page H1 stays `title`,
    // so search intent can be matched without flattening the editorial voice.
    seoTitle: z.string().optional(),
    description: z.string(),
    pubDate: z.coerce.date(),
    updatedDate: z.coerce.date().optional(),
    categories: z.array(z.string()).default([]),
    tags: z.array(z.string()).default([]),
    series: z.string().optional(),
    // Who the story is about and when he lived ("1932–2003", "551–479 BC", "b. 1961").
    // Drives the Almanac list on the homepage and the share image.
    subject: z.string().optional(),
    lifespan: z.string().optional(),
    heroImage: z.string().optional(),
    heroAlt: z.string().optional(),
    draft: z.boolean().default(false),
  }),
});

const guides = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    // seoTitle drives ONLY the <title>/search snippet. The on-page H1 stays `title`,
    // so search intent can be matched without flattening the editorial voice.
    seoTitle: z.string().optional(),
    description: z.string(),
    pubDate: z.coerce.date(),
    updatedDate: z.coerce.date().optional(),
    categories: z.array(z.string()).default([]),
    tags: z.array(z.string()).default([]),
    heroImage: z.string().optional(),
    heroAlt: z.string().optional(),
    draft: z.boolean().default(false),
  }),
});

export const collections = { stories, guides };
