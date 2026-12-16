---
status: draft
---

# Faster Than Light Travel

This is an overview of methods for faster than light travel in the Frontier Colonies universe.

The following methods exist:

- Warp travel
- Hyperspace travel
- Wormholes

## Comparison

| | Warp Travel | Hyperspace Travel | Wormholes |
| --- | --- | --- | --- |
| **Principle** | A bubble of flat space is carried through normal space by contracting space in front of it and expanding it behind. | The ship leaves normal space and crosses hyperspace, where distances are shorter. | A gate pair holds open a tunnel through spacetime between two points. |
| **Ship equipment** | Warp drive and an antimatter or better reactor. | Hyperdrive of the required jump category and shields, usually separate hyperspace shield generators. | None; the gates do the work. |
| **Where it can start and end** | Anywhere, but only to destinations within sensor range. | Only near strong gravity wells, mostly at the zenith and nadir points of stars. Both systems must match the drive's jump category. | Only at gates, and only between two gates within range of each other. |
| **Speed** | Usually limited to 20% of the speed of light; advanced drives go faster. | Set by the ship's sublight speed, the regional distance ratio and hyperspace conditions. | One second per thousand light years. |
| **Range** | Sensor range. | Limited by shield capacity. | Limited by the maximum range of both gates. |
| **Stopping or turning** | Impossible until the destination is reached. | Possible; the ship moves with its own engines. | Not applicable. |
| **Sensors and communication** | Both cut off. | Sensors work; no communication. | – |
| **Turnaround** | – | About one hour of recharge per light year travelled. | None; traffic can pass both ways at the same time. |
| **Main dangers** | Arrival burst (about 1000 km in a 75° cone), permanent space-time tears. | Shield depletion, hyperspace storms, collisions between ships. | Collapse when either gate is destroyed; mental pressure on long-range gates. |
| **Availability** | Any race with an antimatter or better reactor. | Depends on the drive's jump category. | Building gates is beyond most races; existing gates need passwords. |

## Warp Travel

Warp travel is based on the Alcubierre drive, a solution of Einstein's field equations proposed by the physicist Miguel Alcubierre in 1994. Instead of pushing a ship through space, the drive moves a region of space with the ship inside it.

### Principle

The drive creates a warp bubble around the ship. Space in front of the bubble contracts and space behind it expands, so the bubble is carried forward like an object on a moving walkway. Inside the bubble, space stays flat and the ship is at rest relative to its local surroundings.

Because the ship itself does not move through space, the speed of light limit does not apply to the bubble as a whole. Special relativity only forbids local motion faster than light. Space itself has no such limit, much as the early universe expanded faster than light during cosmic inflation. Seen from outside, the bubble can therefore reach any speed, including many times the speed of light.

The geometry is described by the Alcubierre metric:

![Warp travel concept art: bubble formation, ship inside the bubble, and arrival burst](images/warp-travel-concepts.png)

$$ds^2 = -c^2 dt^2 + \left(dx - v_s f(r_s)\, dt\right)^2 + dy^2 + dz^2$$

Here `v_s` is the speed of the bubble and `f(r_s)` is a shaping function that equals 1 inside the bubble and falls to 0 outside it. The thin shell where `f` changes is the bubble wall, where all the distortion of space takes place.

### Properties

- **No acceleration felt**: the ship is in free fall inside the bubble. The crew feels no g-forces, even when the bubble accelerates from rest to many times the speed of light.
- **No time dilation**: clocks on board run at the same rate as clocks at the start and destination. A trip that takes a week for the crew also takes a week for everyone else.
- **No local speed limit**: the ship never moves faster than light relative to the space around it, so no relativistic mass increase or collision shielding against its own speed is needed while the bubble is stable.
- **Tidal stress at the wall**: the bubble wall is a region of extreme spacetime curvature. Matter caught in it is torn apart, so the ship must fit fully inside the flat region.

### Requirements

- **Exotic matter**: the expansion and contraction of space require a region of negative energy density in the bubble wall. Ordinary matter cannot provide this, and negative energy is only known in tiny amounts from quantum effects such as the Casimir effect.
- **Enormous energy**: Alcubierre's original design needed more energy than the mass of the observable universe. Later refinements reduced this dramatically. Chris Van Den Broeck (1999) shrank the outer surface of the bubble while keeping a large interior, and Harold White (2011) proposed reshaping the bubble into a thicker, ring-like wall, bringing the estimate down to roughly the mass-energy of a large spacecraft.
- **Positive-energy variants**: in 2021, Erik Lentz and, independently, Shaun Fell and Lavinia Heisenberg proposed warp solutions that do not need negative energy, though they require huge amounts of ordinary energy and their faster-than-light versions remain disputed. Alexey Bobrick and Gianni Martire showed the same year that any warp drive is in principle a shell of matter with a special shape, and that subluminal warp drives are possible with ordinary matter.

### Known Problems

- **Horizon problem**: at faster-than-light speeds, the front of the bubble is causally disconnected from the ship. The crew cannot send signals to the front wall, so they cannot steer, slow down or stop the bubble while it is superluminal. The bubble's path has to be set up before departure, for example by infrastructure along the route or by a drive that sets the whole trip in advance.
- **Arrival burst**: particles and radiation in the bubble's path collect in the front wall during the trip. When the bubble slows down, they are released as a high-energy burst in front of the ship (Brendan McMonigal, Geraint Lewis and Philip O'Byrne, 2012). On long trips the burst can be strong enough to destroy anything at the destination.
- **Quantum instability**: calculations suggest that Hawking-like radiation builds up at the bubble wall at superluminal speeds, which may make the bubble unstable or heat its interior.
- **Causality**: in principle, faster-than-light travel can be combined into paths that return to the past, creating time travel paradoxes. Whether physics prevents this (for example through chronology protection) is unknown.

### Practical Application

The practical application of the warp drive in the Frontier Colonies universe is bound by the following rules:

> [!IMPORTANT]
>
> 1. A warp drive requires a ship with an antimatter or better reactor to supply the required energy to the drive. While theoretical designs required the use of exotic matter to fuel the drive, this proved to be unnecessary. Although the energy requirements remain high, typical antimatter reactors are capable to produce the necessary volume.
> 2. The ship's path has to be set up when the warp drive is activated, thus it is not possible to warp to points outside sensor range, or rather, it is suicide since you don't know what you will encounter on an invisible path.
> 3. Once the ship enters warp, it can't stop until it reaches its destination.
> 4. When the ship leaves warp, it releases a strong energy burst proportional to the length of the trip. The average warp drive creates a burst that destroys everything in front of the ship up to 1000 km distance in a 75 degree cone. More advanced drives can dampen this effect by reducing the range and angle of the burst, but most cannot negate it.
> 5. During warp, the ship exists inside its bubble, and cannot see out of it. Communications and sensors are cut off.
> 6. A ship travelling at warp speeds tears the space-time continuum apart. This effect is proportional to the speed the ship is travelling at. Space-time repairs itself over time, but too much warp traffic over a given area can create permanent damage. To avoid permanent damage, ships are usually restricted to 20% of the speed of light when using a warp drive. More advanced warp drives can reduce the damage thus increasing the maximum speed. When permanent space-time damage occurs, a tear to another dimension is opened, and depending on where that tear leads, the effects can vary greatly. The most common effect is gravitational anomalies tearing apart ships that try to pass through the same region of space. But a tear that connects to e.g. large black holes can destroy entire star systems.
> 7. Due to the range and speed limitations, warp drives almost solely used for quick in-system travel between stellar bodies. Most races establish safe zones in space where controlled traffic can and should leave warp when arriving to a stellar body or space station to avoid damaging anything. Usually warships are the only ships that can freely use their warp drives to go anywhere within a star system, but the speed restrictions apply to them as well. Also they should exit warp at safe distances from anything to avoid damage.
> 8. Warp weapons exist that utilize the energy burst when leaving warp. These count as weapons of mass destruction everywhere, and are usually heavily controlled.

## Hyperspace Travel

Hyperspace travel uses a separate region of space, or a higher dimension, in which distances are shorter than in normal space. A ship leaves normal space, crosses hyperspace and returns to normal space at its destination. It never moves faster than light locally, but its trip through hyperspace corresponds to a much longer distance in normal space.

### Theoretical Background

Unlike the warp drive, hyperspace has no accepted solution in physics. The idea builds on several real theories:

- **Extra dimensions**: Kaluza–Klein theory (1920s) and later string theory describe the universe with more than three spatial dimensions. In most versions the extra dimensions are curled up too small to notice, but some models allow large extra dimensions.
- **Brane cosmology**: in brane-world models (Lisa Randall and Raman Sundrum, 1999), our universe is a three-dimensional membrane ("brane") floating in a higher-dimensional space called the bulk. Gravity can leak into the bulk, while ordinary matter and light stay on the brane. A path through the bulk could connect two points on the brane more directly than any path along it.
- **Shortcuts through folded space**: if our space is curved or folded in a higher dimension, two points far apart along space may be close together across the fold, like two points on opposite sides of a folded sheet of paper.

The idea itself comes from science fiction. The word "hyperspace" was used for faster-than-light travel in the 1930s, and it is now a common way to explain interstellar travel in fiction.

### Principle

![Hyperspace travel concept art: opening a jump point, crossing hyperspace, and emerging at the destination](images/hyperspace-travel-concepts.png)

- **Entering**: a ship opens a jump point, a passage between normal space and hyperspace, using its hyperdrive. Entering hyperspace needs a large burst of energy at the moment of transition, unlike the continuous energy use of a warp drive.
- **Crossing**: in hyperspace, the ship moves with ordinary engines, but distances are compressed compared to normal space. The ratio between hyperspace distance and normal space distance determines the effective speed.
- **Exiting**: the ship opens a second jump point at its destination and returns to normal space.

### Properties

- **No time dilation**: like the warp drive, the ship never travels near the speed of light locally, so its clock stays in step with normal space.
- **No arrival burst**: the ship does not drag a distortion through normal space, so arriving does not threaten the destination.
- **Navigation**: the position of a jump point in hyperspace has to be mapped to a position in normal space. Without charts, ships can't find their way from one jump point to another.
- **Dependence on space conditions**: strong gravity wells, such as stars are required to create the distortion in hyperspace that allows the opening of jump points between normal space and hyperspace.

### Practical Application

The practical application of hyperspace travel in the Frontier Colonies universe is bound by the following rules:

> [!IMPORTANT]
>
> 1. A jump point to hyperspace can only be opened close to strong gravity wells, e.g. stars or black holes. The better the hyperdrive, the farther out from a star the ship can enter or leave hyperspace. The most advanced engines with the highest jump category are capable of using planets as well. Due to the structure of the gravity well, the most used regions are the zenith and nadir points directly above and below a star.
> 2. A ship has to protect itself from the effects of hyperspace, so it requires shields activated constantly. The area within the shield forms a space-time bubble where the ship can exist while inside hyperspace. Shields cannot recharge in hyperspace, so they are constantly depleting. The shield capacity of the ship thus limits the maximum range it can travel in hyperspace. If the shield fully depletes before the ship leaves hyperspace, it will be destroyed instantly. Since warships rely on their shields in combat, they use separate shield generators for hyperspace travel. This practice is followed by most other ships as well.
> 3. A ship exiting hyperspace cannot immediately re-enter it. Both the hyperdrive and the shields require recharging. This recharge time varies greatly between drives, but for the average engines it's around one hour of recharge for one light year travelled (counting the distance from normal space).
> 4. A ship can move in hyperspace using its regular engines, the maximum sublight speed of the ship defines the distance it can travel in hyperspace before its shields deplete. The conditions in hyperspace will affect this, and can greatly reduce the ship's maximum speed.
> 5. Conditions in hyperspace are constantly changing. It's like travelling the ocean in a sailing ship. There are currents and drifts affecting the ships trying to cross them. There are also storms creating an environment where the ship is just tossed around. These storms also increase the depletion rate of the shields.
> 6. Star systems and hyperdrives are categorized by jump category. A system requires a hyperdrive of the same, or higher category to jump into or jump out of. The larger the star, and thus its gravity well, the lower its category.
> 7. The ratio of distances between normal space and hyperspace varies depending on the region of space. The closer you are to a star's gravity well, the shorter distances become, thus it's easier to travel from star to star than trying to cross a region of space without stars. Under ideal conditions in an average region of a galaxy ships can achieve a speed of about 1 light year per hour for every 1000 km/s of normal maximum speed on their engine.
> 8. Various stellar phenomena, e.g. some types of nebula can cause strong disturbances and storms in hyperspace that make hyperspace travel in those regions very hard if not impossible.
> 9. Ships travelling in hyperspace exist in the bubble of their shield. Unlike warp, sensors work in hyperspace, only restricted by the weather conditions of hyperspace, but communication between ships is not possible. Ships in hyperspace can't send signals out of hyperspace, nor can they receive anything from normal space.
> 10. If two ships collide in hyperspace, the interference of the two shields connecting would disable the shields, thus exposing the ships to hyperspace, which would destroy both ships instantly. Some races developed technology allowing two ships to sync their shield bubbles and thus merge their shields while in hyperspace, allowing multiple ships to travel as a group. But this has to be done before entering hyperspace.
> 11. Normally weapons are unusable in hyperspace. A ship firing its own weapons would disrupt its shield, thus destroy itself by collapsing its own space-time bubble. Some advanced races came up with drone like weapons capable of separating into their own space-time bubble and attack the space-time bubbles of other ships or fleets, effectively capable of destroying entire fleets travelling in hyperspace.
> 12. Crossing the boundary between normal space and hyperspace requires the ship to open a jump point utilizing graviton particles to reduce the boundary distance between the two dimensions to zero momentarily. Utilizing antigraviton particles have the opposite effect, they can increase the boundary disatance, thus making it harder or impossible to open a jump point. Distrupting an open jump point while a ship is passing through usually destroys the ship. Weapons utilizing this effect are basically temporarily increasing the jump category of the stellar body near where they are used.
> 13. The energy required to open a jump point to hyperspace is exponentially proportional to the difference between the jump category of the stellar body used for the jump and the jump category of the hyperdrive. The jump category of the hyperdrive must always be the same or higher. Hyperdrive does not require special types of fuel, but due to the energy requirements, most races can only accomplish it by utilizing antimatter or better energy sources.

## Wormholes

![Wormhole travel concept art: paired gates linked by a stable tunnel and a ship crossing the throat](images/wormhole-travel-concepts.png)

A wormhole is a tunnel through spacetime that connects two distant points. Each end of the tunnel is called a mouth, and the tunnel between them is called the throat. A ship entering one mouth comes out of the other after travelling only the length of the throat, which can be far shorter than the distance between the two mouths in normal space.

### Theoretical Background

Wormholes are valid solutions of Einstein's field equations, but no wormhole has ever been observed.

- **Einstein–Rosen bridge**: in 1935, Albert Einstein and Nathan Rosen showed that the solution for a black hole can be extended into a bridge connecting two separate regions of spacetime. The bridge pinches off too quickly for anything, even light, to cross it, so it cannot be used for travel.
- **Traversable wormholes**: in 1988, Michael Morris and Kip Thorne described wormholes that a ship could cross. To keep the throat open, the throat has to be lined with exotic matter with negative energy density, the same kind of matter the Alcubierre drive needs. Matt Visser later proposed thin-shell wormholes that confine the exotic matter to a narrow frame around the mouth, leaving the throat itself free of it.
- **Quantum connections**: in 2013, Juan Maldacena and Leonard Susskind proposed that wormholes and quantum entanglement may be two descriptions of the same phenomenon ("ER = EPR"). In 2022, a team led by Daniel Jafferis and Maria Spiropulu simulated the dynamics of a traversable wormhole on a quantum computer, though this was a model, not a real tunnel through space.

### Properties

- **No local faster-than-light motion**: as with the other methods, the ship never moves faster than light locally. The shortcut comes entirely from the shape of spacetime.
- **No time dilation inside the throat**: a short throat can be crossed in seconds or minutes, and clocks at both ends stay in step, unless one mouth has been moved at relativistic speed or kept deep in a gravity well.
- **Stability**: without a constant supply of negative energy, a wormhole collapses. Matter passing through also adds mass to the throat and pushes it towards collapse, so the amount and size of traffic is limited.
- **Tidal forces**: the throat has to be wide and gently curved, or the tidal forces inside it tear ships apart.
- **Mouth mass**: each mouth has gravity. Matter that passes through one mouth adds mass to the other mouth and removes it from the first, as seen from outside.

### Known Problems

- **Exotic matter**: as with the warp drive, opening and holding a wormhole needs large amounts of negative energy.
- **Time machines**: if one mouth is moved at a high speed and brought back (Morris, Thorne and Ulvi Yurtsever, 1988), the two mouths end up at different times, and the wormhole becomes a time machine. Stephen Hawking's chronology protection conjecture suggests that physics destroys such a wormhole before it can be used, but this is unproven.
- **Feedback instability**: radiation that loops through a wormhole acting as a time machine may build up until it destroys the wormhole.

### Wormholes in the Frontier Colonies Universe

Travel through wormholes uses gates that create a wormhole between two points in space. The following facts are already established in the bible:

- **Edo gate**: Japanese scientists discovered a gate drifting at the edge of the Edo system in AE.463 and failed to activate it for centuries ([World History](../world_history.md)).
- **Stargates on the technology scale**: in the [Technology Level](technology_level.md) document, wormholes and stargates become the main form of travel at Type 2.4, when even FTL ships are too slow for the distances involved.

### Practical Application

The practical application of wormholes in the Frontier Colonies universe is bound by the following rules:

> [!IMPORTANT]
>
> 1. Travelling via wormholes requires two gates to form the two sides to the connection.
> 2. Gates can be used by any ship without further restrictions, if the size of the gate allows it to pass through.
> 3. Creating new gates is technology that is beyond the capabilities of most races, none of them live in the Milky Way today. Lings are the only race actively expanding by building new gate networks in their own realities. The xrath also possess the technology required for gate construction, but they are not utilizing gates for transportation.
> 4. Wormholes collapse when either end is destroyed.
> 5. Wormholes can form temporarily in natural ways as well. Travelling these natural wormholes is possible, but usually the tidal forces are so strong, that only the sturdiest ships are capable of passing through undamaged.
> 6. Ships travelling through a collapsing wormhole are instantly destroyed.
> 7. Wormhole gates vary greatly in size. Some gates are deployed on planets, and connect two planets for transporting people or small vehicles. Other gates deployed in space are large enough to allow entire fleets to pass through at the same time.
> 8. Wormholes are bi-directional, traffic can pass through in both directions simultaneously.
> 9. The most advanced races have technology that makes it possible to redirect the end of a wormhole from one gate to another, if they gain access to the gate's password.
> 10. All remaining wormhole gates are protected by special passwords that are required for the gate to be reactivated. A different password is required to reconnect a gate to a different gate, thus forming a new wormhole.
> 11. Every wormhole gate has a maximum range. It can only establish wormholes within that range. Both gates forming the wormhole have to support the range between the two gates.
> 12. Travel time through a wormhole is not instant, but for most practical applications, it feels like it. Every thousand light years travelled via wormhole requires one second travel time. Most gates are deployed within a few hundred light years from each other, so travel feels instant. Long distance gates exist that connect points thousands of light years apart, some even allow connections between galaxies, but travel through these gates causes great mental pressure for most intelligent life forms. People feel like getting the whole world falling down and crushing them, so travelling through these gates is usually restricted to the few races that are capable of negating this effect (or hibernate the crew during travel).
> 13. Creating and maintaining wormholes requires a tremendous amount of energy, thus gates are powered by Tier IV or better reactors.
