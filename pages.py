"""Page inventory: URL slug, title, meta description, hero image, schema and FAQ data.

Titles/descriptions are PRESERVED from the live Duda site except where marked
FIXED — those were genuine defects (wrong page's title, duplicate metadata across
four pages, a typo, and a phone number inconsistent with the rest of the site).
Every URL slug matches the live site exactly so no ranking signal is lost.
"""

HERO_DEFAULT = 'construction-worker-hero'

# key = output slug (also the live URL path). '' = home page.
PAGES = [
    {
        'slug': '', 'src': 'index',
        'title': 'Landscape Design and Install Sevier Co. | Mountain Landscapers',
        'desc': 'Landscape design and installation in Sevierville and Sevier County: retaining walls, patios, fire pits, drainage and planting. Free estimates from a local crew.',
        'hero': 'construction-worker-hero',
        'crumbs': [],
        'kind': 'home',
        'service': 'Landscape Design and Installation',
        # The h1 already carries a tap-to-call link, so the hero only needs the
        # second path: a jump to the short form further down this page.
        'heroActions': [('Get My Free Estimate', '#contact-form')],
        'heroTrust': ['Insured', 'Free estimates', 'Same-day callback'],
        'faqs': [
            ('What areas do you cover, and how far will you travel?',
             'The core of our work is Sevier County and the towns around it &mdash; Sevierville, '
             'Pigeon Forge, Gatlinburg, Kodak, Seymour and Knoxville. Past that it depends on the '
             'job. For the right project we will travel further, including out of state, so it is '
             'worth asking.'),
            ('Is there a minimum job size?',
             'No. We will take on a single set of steps as readily as a whole yard.'),
            ('Do you charge for an estimate?',
             'No. Estimates are free. On a design and build project the simple drawing and '
             'project plan are free as well. 3D visuals of the finished design are available for '
             'an additional cost.'),
            ('How soon will I hear back?',
             'We call back the same day.'),
            ('Do you do the work yourselves, or subcontract it?',
             'Both. When we have an experienced technician for the work, we do it ourselves. When we '
             'do not, we bring in the right person from our list of professionals. Gas and '
             'electrical always go to a certified gas installer and licensed electricians.'),
            ('How soon can you start?',
             'It varies with the project, mostly according to how many different trades it needs. '
             'A patio and some planting schedules faster than a job that has to line up gas, '
             'electrical and concrete alongside the landscaping.'),
            ('Can I do the work in stages?',
             'Yes. We can design the whole yard and build it in phases as it suits you. Planning '
             'it all up front means the early stages do not get in the way of the later ones.'),
            ('How does payment work?',
             'A standard deposit is 50%. On a larger project we set up a payment plan instead, '
             'with payments tied to phases of the job being completed.'),
            ('I do not live in Tennessee. Can you still handle my property?',
             'Yes, and it is routine. A great deal of the property here is owned from out of '
             'state, and we are used to running a project for someone who cannot be on site while '
             'it happens.'),
        ],
    },

    # ---------------- service pages ----------------
    {
        'slug': 'excavation', 'src': 'excavation',
        'title': 'Excavation, Grading and Site Work | Mountain Landscapers',
        'desc': 'Excavation, grading, trenching and site prep across Sevier County. Building pads, footings, finish grading and clearing. Insured. Free estimates. 865-280-4642',
        'kind': 'service', 'service': 'Excavation, Grading and Site Work',
        'faqs': [
            ('Will your equipment tear up my yard?',
             'We size the machine to the access rather than the job, so your property sees the smallest machine that can do the work. Some repair to the immediate work area is normal; the rest of the lawn should not be part of it.'),
            ('Do you haul the dirt away?',
             'That is your call. We can haul spoil off, or leave it on site where it is useful &mdash; filling a low corner, building a berm, or backfilling behind a wall. Moving dirt twice costs money.'),
            ('Do you clear trees?',
             'We clear brush, undergrowth, small trees and stumps where they sit in the footprint of the work. A large tree that needs removing on its own account is a job for a tree company, and we will tell you so.'),
            ('Do I need excavation, or just grading?',
             'Often just grading &mdash; reshaping what is already there so it drains correctly. We will look at the ground and tell you which one your project actually needs.'),
        ],
    },
    {
        'slug': 'landscape-design-build', 'src': 'landscape-design-build',
        'title': 'Landscape and Garden Design and Build | Mountain Landscapers',
        'desc': 'Landscape design and installation across Sevier County. Every project starts with a drawn plan, then we build it. Hardscape, planting, lawn and lighting. 865-280-4642',
        'kind': 'service', 'service': 'Landscape Design and Build',
        'hero': 'design-build-before-after',
        'heroSub': 'Every project starts with a simple drawing and a project plan, so you '
                   'see the yard before we build it. The drawing is free.',
        'heroActions': [('Start With the Drawing', '#contact-form'),
                        ('Call {phone}', 'TEL')],
        'heroTrust': ['Insured', 'Free estimates', 'Same-day callback'],
        'faqs': [
            ('Do I get to see a design before you start?',
             'Yes. Every design and build project gets a plan drawn in our design software, so you can see the layout and change it before anything is built. 3D visuals of the finished design are available for an additional cost.'),
            ('Can I do the work in stages?',
             'Yes. We can design the whole yard and build it in phases as it suits you. Planning it all up front means the early stages do not get in the way of the later ones.'),
            ('What does a design and build project cover?',
             'It can take in hardscape (patios, retaining walls, walkways and steps), planting, lawn from seed or sod, and features such as landscape lighting, water features and fire features.'),
            ('Do you do garden and flower bed design?',
             'Yes. Planting beds, shrubs and seasonal flowers are part of most design and build projects, and we will plan and plant a garden bed on its own too.'),
            ('Do you build what you design, or hand the plan to someone else?',
             'We build it. The same people handle the excavation, drainage, concrete, walls, lighting and planting, which is why water, grade and structure end up agreeing with each other.'),
        ],
    },
    {
        'slug': 'outdoor-living', 'src': 'outdoor-living',
        'title': 'Outdoor Living Spaces | Mountain Landscapers',
        'desc': 'Fire pits, pergolas, seating walls and outdoor living spaces across Sevier County. Built with the grading, wall and concrete work underneath. Free estimates. 865-280-4642',
        'kind': 'service', 'service': 'Outdoor Living Spaces',
        'faqs': [
            ('Do you build the whole space, or just the fire pit?',
             'The whole space. A recent back yard needed grading, an engineered retaining wall, about 20 yards of concrete, artificial turf, gas, electrical and a railing before the fire feature went in. We do the earth, wall, concrete and hardscape ourselves and bring in a certified gas installer and licensed electricians for their parts.'),
            ('Can I build it in stages?',
             'Yes, and it is worth planning the whole thing even if you build part of it now. Getting the grade, the pad and the utilities right the first time costs far less than reopening the yard in two years.'),
            ('Gas or wood burning fire pit?',
             'Either. Gas is the more common request and needs a gas line run by a certified installer, which we coordinate as part of the job.'),
            ('Do you handle permits and inspections?',
             'Where the work requires an engineer or a permit, it gets one. The gas and electrical on these projects is done by licensed trades so it goes in to code.'),
        ],
    },
    {
        'slug': 'concrete', 'src': 'concrete',
        'title': 'Concrete Driveways, Walkways and Patios | Mountain Landscapers',
        'desc': 'Concrete driveways, walkways, patios and steps across Sevier County. Broom, stamped and colored finishes. We do our own base prep. Free estimates. 865-280-4642',
        'kind': 'service', 'service': 'Concrete Driveways, Walkways and Patios',
        'hero': 'concrete-stamped-walkway-cabin',
        'faqs': [
            ('Do you replace concrete that&rsquo;s already cracked?',
             'Yes. We break out the failing slab, haul it off, correct whatever caused it to fail, and pour new. Fixing the cause matters &mdash; otherwise the new pour goes the same way as the old one.'),
            ('Do you do the base prep, or just the pour?',
             'We do the whole thing: excavation, grading, compacting the base, setting forms and pouring. A slab is only as good as the ground under it.'),
            ('Can you do stamped or colored concrete?',
             'Yes. We pour broom-finished, stamped and colored concrete. Stamped and tinted work is common on walkways and patios where a plain grey slab would look out of place.'),
            ('How big a job will you take on?',
             'From a set of steps up through driveways and multi-building sites. If a pour is larger than we would take on by ourselves, we bring in partners we work with rather than stretch a crew too thin over it.'),
        ],
    },
    {
        'slug': 'drainage', 'src': 'drainage', 'hero': 'drainage-french-drain-run',
        'title': 'Yard Drainage and Water Management | Mountain Landscapers',
        'desc': 'Standing water, a soggy yard, or water against the foundation? We install French drains, catch basins and regrading across Sevier County. Free estimates. 865-280-4642',
        'kind': 'service', 'service': 'Yard Drainage and Water Management',
        'heroSub': 'One crew to rule them all &mdash; backyards to condos.',
        'heroActions': [('Get My Free Estimate', '#contact-form'),
                        ('Call {phone}', 'TEL')],
        'heroTrust': ['Insured', 'Free estimates', 'Same-day callback'],
        'faqs': [
            ('Do I need a French drain, or would regrading fix it?',
             'Often regrading alone will do it, and it&rsquo;s the simpler solution when the ground cooperates. We&rsquo;ll look at where the water is coming from and tell you which one your yard actually needs.'),
            ('Will you tear up my whole lawn?',
             'No. Drainage work is trenched along the path the water needs to take, not across the whole yard, and we finish the disturbed ground the way you&rsquo;ve chosen &mdash; seed and hay, sod, or decorative stone.'),
            ('Do you take on large or commercial drainage jobs?',
             'Yes. We have planned and installed drainage for condominium properties and worked alongside engineers on projects that needed one, as well as everyday back-yard drainage.'),
            ('What does yard drainage cost?',
             'It depends on the size of the problem and the finish you want. Estimates are free &mdash; we&rsquo;ll come look at it and tell you.'),
        ],
    },
    {
        'slug': 'retaining-walls', 'src': 'retaining-walls',
        'hero': 'retaining-wall-finished-hero',
        'heroSub': 'A complicated slope or standing water does not fix itself. We design and '
                   'install retaining walls in concrete block, stone and brick across '
                   'Sevier County.',
        'heroActions': [('Get My Free Estimate', '#contact-form'),
                        ('Call {phone}', 'TEL')],
        'heroTrust': ['Insured', 'Free estimates', 'Same-day callback'],
        # Verbatim from the Google Business Profile — nothing here is written by us.
        'reviewRating': 'GBP',
        'reviews': [
            ('Mountain Landscapers did a wonderful job on my landscaping project. The cabin sits '
             'on a ridge and I needed a creative design to give it some curb appeal. The guys '
             'worked hard on the stone wall and then added some beautiful rock and flowers to '
             'make it all blend in. They were detailed and easy to work with and that&rsquo;s '
             'important since I live in another state. I highly recommend them for your next '
             'project.', 'Emily P. &middot; Google review'),
            ('My new favorite business in Sevierville! The team was amazing start to finish. '
             'Thank you.', 'Lynn H. &middot; Google review, retaining wall design'),
        ],
        'faqs': [
            ('What goes in behind the wall so it does not fail?',
             'Every wall we install has drainage pipe behind it at the base, and on some walls a '
             'second run inside the gravel footing. Which pipe depends on the engineer&rsquo;s spec '
             '&mdash; sometimes corrugated perforated, sometimes schedule 40 PVC with belly holes. '
             'Clean #57 gravel goes in behind the wall, and how much depends on how large the wall '
             'is. We always put 7 oz geofabric between the gravel and the dirt so the two do not '
             'mix. Depending on the height of the wall, we also run geogrid back through the gravel '
             'and soil to the manufacturer&rsquo;s specification or the engineered plan.'),
            ('How deep is the base, and what stops the wall settling?',
             'The base is either concrete or #10 gravel, depending on the type of wall, and it is '
             'typically at least 8 inches thick. The size of the footing is not a rule of thumb '
             '&mdash; it comes from the engineered plan or the block manufacturer&rsquo;s '
             'specification for that wall.'),
            ('Do I need a permit for a retaining wall in Sevier County?',
             'In Sevier County you need a permit if the wall is going to exceed 4 feet in height.'),
            ('What about wooden retaining walls?',
             'We build in concrete block, stone and brick. Wood does not take on water well, and '
             'failing wooden walls are one of the most common reasons people call us &mdash; '
             'usually to put a block wall in where a timber one has given way.'),
            ('How long does a retaining wall take to build?',
             'Anywhere from one to four weeks, depending on the size of the wall and how unusual '
             'the situation is. A lot of walls are needed because of a critical slope, and those '
             'can take longer because access and working space are limited.'),
            ('Do you handle the drainage and grading around the wall too?',
             'Yes. Most of our retaining wall contracts include drainage management, with grading '
             'shaped around the wall to take water where it needs to go.'),
            ('What if the wall is holding up a driveway or a structure?',
             'Then engineered plans matter, and that is usually step one. It is a high-liability '
             'situation, so the right move is to get in touch early and let us start the '
             'engineering process. We work with engineers we trust on a regular basis.'),
            ('Is the wall under warranty?',
             'Yes. All of our work includes a 30-day warranty, except living things such as plants '
             'and sod. Longer warranties are optional, so you only pay for one if you want it.'),
        ],
        'title': 'Retaining Wall Installation in Sevierville, TN | Mountain Landscapers',
        'desc': "Enhance your property with expert retaining wall solutions. Custom designs that harmonize with East Tennessee's climate. Contact us for functional beauty.",
        'kind': 'service', 'service': 'Retaining Wall Design and Installation',
    },
    {
        'slug': 'fire-pits', 'src': 'fire-pits',
        'title': 'Custom Fire Pit Design and Installation | Mountain Landscapers',
        'desc': 'Gather around warmth and beauty with our custom fire pit installations. Transform your outdoor space into a captivating haven of relaxation.',
        'kind': 'service', 'service': 'Fire Pit Design and Installation',
        'faqs': [
            ('What are your fire pits built from?',
             'Retaining wall block, stacked stone or poured concrete. The concrete ones can be stamped and dyed to match the patio around them.'),
            ('Can you build a smokeless fire pit?',
             'Yes. One of our favorite builds so far is a fully custom smokeless fire pit with its own stone veneer and custom caps, set in a flagstone patio lit with LEDs.'),
        ],
    },
    {
        'slug': 'water-features', 'src': 'water-features',
        'title': 'Top-Notch Water Features | Mountain Landscapers',
        'desc': 'Ponds, waterfalls and custom water features designed and installed in Sevierville and across Sevier County. Free estimates: (865) 280-4642.',
        'kind': 'service', 'service': 'Water Feature Design and Installation',
        'faqs': [
            ('What kinds of water features do you install?',
             'Small ones and very large ones. We have installed frog ponds, vase-style fountains and single-boulder features, and one water feature that wraps around an entire house with boulder grottos and ends in a large pool.'),
        ],
    },
    {
        'slug': 'outdoor-lighting-design', 'src': 'outdoor-lighting-design',
        'title': 'Beautiful Outdoor Lighting Design | Mountain Landscapers',
        'desc': 'Landscape lighting designed and installed for homes and cabins in Sevierville, Seymour and Sevier County. Cast Lighting or your own. Free estimates.',
        'kind': 'service', 'service': 'Outdoor Lighting Design and Installation',
        'faqs': [
            ('What brand of outdoor lighting do you install?',
             'We offer Cast Lighting fixtures and install them ourselves.'),
            ('Can I supply my own lights?',
             'Yes. If you already have fixtures or would rather buy your own, we will install those instead.'),
            ('How much does outdoor lighting cost?',
             'It depends on how many fixtures you want, how far the wire has to run, and whether anything '
             'has to be hard-wired into the house by an electrician. We price it after seeing the property, '
             'and the estimate is free.'),
            ('Can lighting go in at the same time as a patio, wall or fire pit?',
             'Yes, and that&rsquo;s the easiest time to do it. We build the hardscape ourselves, so the wire '
             'can be run before the stone or concrete goes down instead of cutting into it later.'),
            ('Do you install landscape lighting in Seymour?',
             'Yes. We install lighting in Seymour, Sevierville, Pigeon Forge, Gatlinburg, Wears Valley, Kodak, '
             'Boyds Creek and Pittman Center, and up into Knoxville.'),
            ('Is outdoor lighting work under warranty?',
             'Yes. All of our work includes a 30-day warranty, except living things such as plants and sod. '
             'Longer warranties are optional, so you only pay for one if you want it.'),
        ],
    },
    {
        'slug': 'pressure-washing', 'src': 'pressure-washing',
        'title': 'Pressure Washing | Mountain Landscapers',
        'desc': 'Pressure washing for driveways, patios, walkways and other outdoor surfaces in Sevierville and Sevier County. Free estimates: (865) 280-4642.',
        'kind': 'service', 'service': 'Pressure Washing',
    },
    {
        'slug': 'shrub-care', 'src': 'shrub-care',
        'title': 'Shrub Care | Mountain Landscapers',
        'desc': 'Shrub pruning, shaping, and pest and disease care for Sevierville and Sevier County properties. Free estimates: (865) 280-4642.',
        'kind': 'service', 'service': 'Shrub Care and Trimming',
    },
    {
        'slug': 'leaf-removal', 'src': 'leaf-removal',
        # FIXED: 'Remobal' typo; phone changed to the site-wide number.
        'title': 'Leaf Removal | Mountain Landscapers',
        'desc': 'Need professional leaf removal in Sevierville? Whatever the size or shape of your property, Mountain Landscapers can clear it. Call 865-280-4642.',
        'kind': 'service', 'service': 'Leaf Removal and Leaf Blowing',
    },
    {
        'slug': 'hardscapes', 'src': 'hardscapes',
        'title': 'Hardscapes and Patios in Sevierville, TN | Mountain Landscapers',
        'desc': 'Patios, walkways, steps and flagstone built on a base we prepare ourselves, across Sevierville and Sevier County. Free estimates: (865) 280-4642.',
        'kind': 'service', 'service': 'Hardscape Design and Construction',
        'hero': 'hardscapes-flagstone-firepit',
        'heroSub': 'Patios, walkways and steps built across Sevier County &mdash; on a base we '
                   'prepare ourselves, because that is what decides whether they stay flat.',
        'heroActions': [('Get My Free Estimate', '#contact-form'),
                        ('Call {phone}', 'TEL')],
        'heroTrust': ['Insured', 'Free estimates', 'Same-day callback'],
        'faqs': [
            ('Is your hardscape work under warranty?',
             'Yes. All of our work includes a 30-day warranty, except living things such as plants and sod. Longer warranties are optional, so you only pay for one if you want it.'),
        ],
    },
    {
        'slug': 'irrigation-services', 'src': 'irrigation-services',
        'title': 'Irrigation Install and Service | Mountain Landscapers',
        'desc': 'Sprinkler and drip irrigation installed, repaired and winterized in Sevierville and Sevier County. Free estimates: (865) 280-4642.',
        'kind': 'service', 'service': 'Irrigation Installation and Service',
        'faqs': [
            ('How much does an irrigation system cost in Sevierville?',
             'Costs depend on your yard size, water source, and system type. We offer free estimates to give you accurate pricing.'),
            ('Do I need both sprinklers and drip irrigation?',
             'Many properties use both&mdash;sprinklers for lawns and drip systems for plants or gardens. We can design a custom setup based on your landscape.'),
            ('How long does installation take?',
             'Most irrigation systems can be installed in one to three days, depending on property size and complexity.'),
            ('Do you offer irrigation system maintenance?',
             'Yes! We provide ongoing maintenance, seasonal adjustments, and winterization to keep your system working all year long.'),
        ],
    },
    {
        'slug': 'lawn-care', 'src': 'lawn-care',
        'title': 'Lawn Care and Yard Maintenance | Mountain Landscapers',
        'desc': 'If you are looking for lawn mowing and lawn care services, Mountain Landscapers is here for you. Reach out to get a quote today! 865-280-4642',
        'kind': 'service', 'service': 'Lawn Care and Yard Maintenance',
        'faqs': [
            ('How often should I have my lawn mowed?',
             'Most homeowners choose weekly mowing during the growing season. We can also set up biweekly service depending on your lawn and budget.'),
            ('Do you offer one-time cuts or cleanups?',
             'Yes! We offer both one-time services and scheduled plans.'),
            ('What areas do you serve?',
             'We provide lawn care in Sevierville and nearby areas. Tell us your location, and we&rsquo;ll confirm availability.'),
            ('Can you help with weeds and yard health?',
             'We provide basic weed control support and can recommend the best steps to improve lawn health.'),
        ],
    },

    {
        'slug': 'patios', 'src': 'patios',
        'title': 'Paver, Flagstone and Concrete Patios in Sevierville, TN | Mountain Landscapers',
        'desc': 'Paver, flagstone and concrete patios, walkways and steps across Sevier County, built on a base we dig and compact ourselves. Free estimates: (865) 280-4642.',
        'kind': 'service', 'service': 'Paver, Flagstone and Concrete Patios',
        'hero': 'hardscapes-flagstone-firepit',
        'heroSub': 'Paver, flagstone and concrete patios across Sevier County, on a base we dig, '
                   'grade and compact ourselves.',
        'heroActions': [('Get My Free Estimate', '#contact-form'), ('Call {phone}', 'TEL')],
        'heroTrust': ['Insured', 'Free estimates', 'Same-day callback'],
        'faqs': [
            ('Pavers, flagstone or concrete?',
             'Pavers give an even, finished surface in many colors and patterns, and a paver can be lifted and reset later. Flagstone suits cabins, curves and slopes, and every piece is different. Stamped and colored concrete gives a stone look as one continuous slab. We build all three and will tell you which fits the spot.'),
            ('Do you do the base, or just the stone?',
             'The base too. We excavate, grade and compact it ourselves, because that is what decides whether the patio stays flat.'),
            ('My yard is sloped. Can I still have a patio?',
             'Usually, yes. On a slope the flat area often comes from a retaining wall, with drainage behind it, and the patio goes on top.'),
            ('Do you charge for an estimate?',
             'No. Estimates are free, and on design and build projects the simple drawing and project plan are free too.'),
        ],
    },

    # Added 23 Nov 2026 from the hardscaping ranking research: the three searches
    # with the least competition in Sevier County that the site had no page for.
    {
        'slug': 'outdoor-kitchens', 'src': 'outdoor-kitchens',
        'title': 'Outdoor Kitchens in Sevierville, TN | Mountain Landscapers',
        'desc': 'Outdoor kitchens and grill stations across Sevier County, built with the pad, the gas line and the power they need. Free estimates: (865) 280-4642.',
        'kind': 'service', 'service': 'Outdoor Kitchens and Grill Stations',
        'hero': 'outdoorliving',
        'heroSub': 'Grill stations and outdoor kitchens across Sevier County, built with the '
                   'pad, the gas line and the power they need.',
        'heroActions': [('Get My Free Estimate', '#contact-form'), ('Call {phone}', 'TEL')],
        'heroTrust': ['Insured', 'Free estimates', 'Same-day callback'],
        'faqs': [
            ('How much does an outdoor kitchen cost in Sevierville?',
             'There is no honest flat number, because most of the cost is the site work: the pad, any wall needed to make a flat spot, and how far the gas and power have to run. A grill station on a patio you already have is a small job. A full kitchen on a slope is a much bigger one. We&rsquo;ll look at the yard and price it for free.'),
            ('Can you add an outdoor kitchen to a patio I already have?',
             'Often, yes. It depends on whether the patio&rsquo;s base can carry the weight of an island and whether gas and power can reach it without tearing the patio up. We check both when we come out.'),
            ('Who runs the gas line and the electrical?',
             'A certified gas installer runs the gas line and licensed electricians do the power. We bring them in and schedule them as part of the job, so it goes in to code and you deal with one company.'),
            ('Does an outdoor kitchen need a permit?',
             'It depends on what the job includes. Where the work needs a permit or an engineer, it gets one. In Sevier County, for example, a retaining wall over 4 feet needs a permit, and that comes up when a slope has to be held back to make room for the kitchen.'),
            ('What is the island made of?',
             'Whatever suits the space and the budget. Every island is custom, and we show you a range of options before you choose.'),
            ('Can I build the patio now and the kitchen later?',
             'Yes. Tell us at the start, so the pad is sized for the island and the gas and power are planned while the ground is open. That costs far less than cutting into a finished patio later.'),
        ],
    },
    {
        'slug': 'paver-driveways', 'src': 'paver-driveways',
        'title': 'Paver Driveways in Sevierville, TN | Mountain Landscapers',
        'desc': 'Paver driveways, aprons and parking pads across Sevier County, laid on at least 4 inches of tamped base stone. Free estimates: (865) 280-4642.',
        'kind': 'service', 'service': 'Paver Driveways',
        'hero': 'hardscapegarden',
        'heroSub': 'Paver driveways, aprons and parking pads across Sevier County, on a base '
                   'built to carry vehicles.',
        'heroActions': [('Get My Free Estimate', '#contact-form'), ('Call {phone}', 'TEL')],
        'heroTrust': ['Insured', 'Free estimates', 'Same-day callback'],
        'faqs': [
            ('How much does a paver driveway cost in Sevierville?',
             'It depends on the size, the slope, how much digging the base needs and whether an old driveway has to come out first. We don&rsquo;t quote a driveway without measuring it. The estimate is free.'),
            ('Can you replace my cracked concrete driveway with pavers?',
             'Yes. We break out the old slab, haul it off, fix whatever made it fail, then build the base and lay pavers. Fixing the cause matters, or the new driveway goes the same way as the old one.'),
            ('Will pavers work on a steep driveway?',
             'Sometimes. On a steep grade, broom-finished concrete is often the better choice because it stays grippy when wet. We build both and will tell you which suits your driveway after we see it.'),
            ('How thick is the base under a paver driveway?',
             'At least 4 inches of base stone, tamped and screeded level where needed. Before that the ground is excavated as far as it needs, and soil is brought in wherever the driveway has to be raised.'),
            ('What happens if one spot sinks later?',
             'Pavers can be lifted, the base corrected underneath, and the same pavers set back down. That is the main advantage over a slab, which has to be broken out and poured again.'),
        ],
    },
    {
        'slug': 'retaining-walls-gatlinburg', 'src': 'retaining-walls-gatlinburg',
        'title': 'Retaining Walls in Gatlinburg, TN | Mountain Landscapers',
        'desc': 'Retaining walls for steep Gatlinburg lots and cabins: engineered plans, block and stone walls, and drainage behind every wall. Free estimates: (865) 280-4642.',
        'kind': 'service', 'service': 'Retaining Walls in Gatlinburg',
        # a service page scoped to one town: schema and breadcrumbs follow these two
        'areaCity': 'Gatlinburg', 'parent': 'retaining-walls',
        'hero': 'retaining-wall-finished-hero',
        'heroSub': 'Engineered block and stone walls for steep Gatlinburg lots, with jobs run '
                   'for owners who live out of state.',
        'heroActions': [('Get My Free Estimate', '#contact-form'), ('Call {phone}', 'TEL')],
        'heroTrust': ['Insured', 'Free estimates', 'Same-day callback'],
        'faqs': [
            ('Do I need a permit for a retaining wall in Gatlinburg?',
             'It depends on the wall&rsquo;s height and on whether the lot is inside Gatlinburg city limits or out in the county. In Sevier County, any wall over 4 feet needs a permit. We check which rules apply to your lot before we price the job.'),
            ('My timber retaining wall is leaning. Can it be repaired?',
             'Usually it needs replacing. Wood does not take on water well, and failing timber walls are one of the most common reasons people call us. We normally put a block wall in where the timber one has given way.'),
            ('Does my wall need an engineer?',
             'If it holds up a driveway or a structure, yes, and that is the first step. We work with engineers we trust on a regular basis and start that process for you.'),
            ('How long does a retaining wall take on a steep Gatlinburg lot?',
             'Anywhere from one to four weeks. Gatlinburg walls tend toward the longer end, because access and working space on a steep slope are limited.'),
            ('I live out of state. Can you build the wall without me there?',
             'Yes, and it is routine. You get the plan and the quote by email, you can sign online, and any change is approved by you before we make it.'),
        ],
    },

    # ---------------- city pages ----------------
    {
        'slug': 'sevierville', 'src': 'sevierville',
        # FIXED: shared the home page's exact title + description (4-way duplicate).
        'title': 'Landscaping in Sevierville, TN | Mountain Landscapers',
        'desc': 'Landscape design and installation in Sevierville, TN. Retaining walls, hardscapes, fire pits, water features and lawn care. Call (865) 280-4642 for a free quote.',
        'kind': 'city', 'city': 'Sevierville',
        'hero': 'retaining-wall-finished-hero',
        'heroSub': 'Retaining walls, patios, drainage and planting for Sevierville homes and '
                   'cabins, designed and built by the same local crew.',
        'heroActions': [('Get My Free Estimate', '#contact-form'), ('Call {phone}', 'TEL')],
        'heroTrust': ['Insured', 'Free estimates', 'Same-day callback'],
    },
    {
        'slug': 'gatlinburg', 'src': 'gatlinburg',
        'title': 'Landscaping in Gatlinburg, TN | Mountain Landscapers',
        'desc': 'Retaining walls, drainage, lot clearing and planting for Gatlinburg cabins and homes on steep lots, including owners out of state. Call (865) 280-4642.',
        'kind': 'city', 'city': 'Gatlinburg',
        'hero': 'retaining-wall-build-crew',
        'heroSub': 'Walls, drainage and planting for steep Gatlinburg lots, with jobs run for '
                   'owners who live out of state.',
        'heroActions': [('Get My Free Estimate', '#contact-form'), ('Call {phone}', 'TEL')],
        'heroTrust': ['Insured', 'Free estimates', 'Same-day callback'],
    },
    {
        'slug': 'seymour', 'src': 'seymour',
        'title': 'Landscaping in Seymour, TN | Mountain Landscapers',
        'desc': 'Landscape design, retaining walls, lawn care and hardscapes for Seymour, TN homes and businesses. Free quotes from a local crew. Call (865) 280-4642.',
        'kind': 'city', 'city': 'Seymour',
    },
    {
        'slug': 'pigeon-forge', 'src': 'pigeon-forge',
        'title': 'Landscaping in Pigeon Forge, TN | Mountain Landscapers',
        'desc': 'French drains, retaining walls, walkways and fire pit areas for Pigeon Forge cabins and homes on hillside lots. Free estimates: (865) 280-4642.',
        'kind': 'city', 'city': 'Pigeon Forge',
        'hero': 'rockretainingwall',
        'heroSub': 'Drainage, retaining walls and finished yards for hillside cabins and homes '
                   'in Pigeon Forge.',
        'heroActions': [('Get My Free Estimate', '#contact-form'), ('Call {phone}', 'TEL')],
        'heroTrust': ['Insured', 'Free estimates', 'Same-day callback'],
    },

    # ---------------- blog ----------------
    {
        'slug': 'our-blog', 'src': 'our-blog',
        # FIXED: shared the generic home-page title with 5 other pages.
        'title': 'East Tennessee Landscaping Blog | Mountain Landscapers',
        'desc': 'Seasonal landscaping tips, leaf removal advice and yard care ideas for Sevierville and East Tennessee from the Mountain Landscapers crew.',
        'kind': 'blog-index',
    },
    {
        'slug': 'mastering-the-art-of-leaf-removal-practical-tips-for-a-tidy-yard',
        'src': 'mastering-the-art-of-leaf-removal-practical-tips-for-a-tidy-yard',
        'title': 'Mastering the Art of Leaf Removal: Practical Tips for a Tidy Yard',
        'desc': 'Practical leaf removal tips for a tidy yard: choosing tools, timing your cleanups, mulching, tarps and when to call in a professional crew.',
        'kind': 'post', 'date': '2023-11-26', 'hero': '20190122-adobestock_278854996',
    },
    {
        'slug': 'seasonal-landscaping-tips-thriving-in-sevierville-s-climate',
        'src': 'seasonal-landscaping-tips-thriving-in-sevierville-s-climate',
        'title': "Seasonal Landscaping Tips: Thriving in Sevierville's Climate",
        'desc': "Season-by-season landscaping tips for Sevierville's climate — what to plant, prune, mulch and prep so your yard thrives all year in East Tennessee.",
        'kind': 'post', 'date': '2023-11-26', 'hero': 'adobestock_597817140',
    },
    {
        'slug': 'elevate-your-winter-landscape-great-landscaping-ideas-for-the-season',
        'src': 'elevate-your-winter-landscape-great-landscaping-ideas-for-the-season',
        'title': 'Elevate Your Winter Landscape: Great Landscaping Ideas for the Season',
        'desc': 'Winter landscaping ideas for East Tennessee yards: evergreen structure, hardscapes, outdoor lighting and fire pits that carry a property through the cold.',
        'kind': 'post', 'date': '2023-12-11', 'hero': '20211126-adobestock_472692516',
    },
    {
        'slug': 'simple-tips-for-preparing-your-landscaping-for-winter',
        'src': 'simple-tips-for-preparing-your-landscaping-for-winter',
        'title': '8 short Tips for Preparing Your Property for Winter!',
        'desc': 'Eight short, practical tips for getting your Sevierville property ready for winter — leaves, irrigation, pruning, mulch and protecting your hardscapes.',
        'kind': 'post', 'date': '2023-11-13', 'hero': 'adobestock_315451265',
    },

    # ---------------- utility pages ----------------
    {
        'slug': 'contact', 'src': 'contact',
        'title': 'Contact Mountain Landscapers | Get in Touch Today',
        'desc': 'Reach out to Mountain Landscapers for your landscaping needs. Discuss garden design, retaining walls, and more with East Tennessee experts.',
        'kind': 'contact',
    },
    {
        'slug': 'apply', 'src': 'apply',
        # FIXED: shared the generic home-page title.
        'title': 'Landscaping Jobs in Sevierville, TN | Mountain Landscapers',
        'desc': 'Now hiring landscape crew and sales roles in Sevierville, TN. Weekly pay, real advancement and a team that shows up for each other. Apply today.',
        'kind': 'page',
    },
    {
        'slug': 'thank-you', 'src': 'thank-you',
        'noindex': True,   # form-confirmation page: not a search result
        'title': 'Thank You for Choosing Mountain Landscapers',
        'desc': "Thank you for considering Mountain Landscapers. We're excited to make your outdoor dreams a reality. Your satisfaction is our commitment.",
        'kind': 'page',
    },
    {
        'slug': 'thankyousf', 'src': 'thankyousf',
        'noindex': True,   # form-confirmation page: not a search result
        'title': 'Thank You | Mountain Landscapers',
        'desc': 'Thank you for submitting your form. A member of the Mountain Landscapers team will be in touch shortly.',
        'kind': 'page',
    },
    {
        'slug': 'accessibility', 'src': 'accessibility',
        'title': 'Accessibility Statement | Mountain Landscapers',
        'desc': "Mountain Landscapers' accessibility statement: our ongoing commitment to making mtnlandscapers.com usable for everyone, and how to reach us with issues.",
        'kind': 'page',
    },
    {
        'slug': 'privacy-policy', 'src': 'privacy-policy',
        'title': 'Privacy Policy | Mountain Landscapers',
        'desc': 'How Mountain Landscapers collects, uses and protects the information you share with us through our website, forms and text messages.',
        'kind': 'page',
    },
    {
        'slug': 'tos', 'src': 'tos',
        'title': 'Terms of Service | Mountain Landscapers',
        'desc': 'The terms that govern your use of the Mountain Landscapers website and the landscaping services we provide in Sevier County, Tennessee.',
        'kind': 'page',
    },
]

# Main navigation. Reorganized 23 Nov 2026: the old menu mirrored the Duda site
# (one 16-item "Services" list plus an "Industrial Services" list repeating nine
# of them, and no way to reach a town page from the header). Services are now
# grouped by the kind of job, hardscapes first because that is the work the
# business wants, and the town pages have their own menu.
# (Tree removal was discontinued: /tree-removal-and-service 301s to the home
# page via vercel.json.)
HARDSCAPE_LINKS = [
    ('Hardscapes', '/hardscapes'),
    ('Patios', '/patios'),
    ('Paver Driveways', '/paver-driveways'),
    ('Retaining Walls', '/retaining-walls'),
    ('Fire Pits', '/fire-pits'),
    ('Outdoor Kitchens', '/outdoor-kitchens'),
    ('Outdoor Living', '/outdoor-living'),
    ('Concrete', '/concrete'),
]
LANDSCAPE_LINKS = [
    ('Landscape Design & Build', '/landscape-design-build'),
    ('Drainage', '/drainage'),
    ('Excavation', '/excavation'),
    ('Irrigation', '/irrigation-services'),
    ('Outdoor Lighting', '/outdoor-lighting-design'),
    ('Water Features', '/water-features'),
]
YARD_CARE_LINKS = [
    ('Lawn Care', '/lawn-care'),
    ('Shrub Care', '/shrub-care'),
    ('Leaf Removal', '/leaf-removal'),
    ('Pressure Washing', '/pressure-washing'),
]
# Town pages come from site.config.json (cityPages); these are the service
# pages written for one town, listed under them.
AREA_SERVICE_LINKS = [
    ('Gatlinburg Retaining Walls', '/retaining-walls-gatlinburg'),
]


def _menu(links):
    return [{'label': l, 'href': h} for l, h in links]


NAV = [
    {'label': 'Hardscapes', 'children': _menu(HARDSCAPE_LINKS)},
    {'label': 'Landscaping', 'children': _menu(LANDSCAPE_LINKS)},
    {'label': 'Yard Care', 'children': _menu(YARD_CARE_LINKS)},
    {'label': 'Service Areas', 'children': 'AREAS'},   # filled in by build.py
    {'label': 'Blog', 'href': '/our-blog'},
    {'label': 'Contact', 'href': '/contact'},
]

# Footer: the same three groups, in the same order as the header.
FOOTER_GROUPS = [
    ('Hardscapes', HARDSCAPE_LINKS),
    ('Landscaping', LANDSCAPE_LINKS),
    ('Yard Care', YARD_CARE_LINKS),
]
FOOTER_SERVICES = HARDSCAPE_LINKS + LANDSCAPE_LINKS + YARD_CARE_LINKS

FOOTER_NAV = [
    ('Home', '/'),
    ('Contact', '/contact'),
    ('Blog', '/our-blog'),
    ('Client Portal', 'PORTAL'),
    ('Privacy Policy', '/privacy-policy'),
    ('Terms', '/tos'),
    ('Accessibility', '/accessibility'),
    ('Sitemap', '/sitemap.xml'),
]
