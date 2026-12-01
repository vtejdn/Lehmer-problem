\\ Run from the repository root with PARI/GP 2.17.4 or compatible GP.
\\ The input range, additional ternary height and output columns are fixed below.

classorder(invariants, coordinates) = {
  my(order = 1);
  for(i = 1, #invariants,
    order = lcm(order, invariants[i] / gcd(invariants[i], coordinates[i]))
  );
  return(order);
}

quarticprime(field, candidate, V) = {
  my(primes = select(P -> P.f == 4, idealprimedec(field, 2)), ray);
  if(#primes != 1 || idealval(field, V, primes[1]) < 1, error("unexpected prime above two"));
  ray = bnrinit(field, [idealhnf(field, primes[1]), [1]], 1);
  return(classorder(ray.cyc, bnrisprincipal(ray, candidate, 0)));
}

checkheight(q) = {
  my(L = 2*q + 1, roots, f, field, V = x*(x+1), ray, candidate, orders);
  roots = select(t -> (t^2-t-1) % L == 0, vector(L, i, i-1));
  if(!#roots, return());
  f = x^5 - q*((x+1)^5-x^5);
  field = bnfinit(f, 1);
  if(field.r1 != 1 || bnfcertify(field) != 1, error("uncertified field at ", q));
  ray = bnrinit(field, [idealhnf(field, V), [1]], 1);
  orders = vector(#roots);
  for(i = 1, #roots,
    candidate = idealadd(field, L, 1+(2-roots[i])*V);
    if(idealnorm(field, candidate) != L^2, error("unexpected extended norm at ", [q,roots[i]]));
    orders[i] = [roots[i], classorder(field.cyc, bnfisprincipal(field, candidate, 0)), classorder(ray.cyc, bnrisprincipal(ray, candidate, 0))];
    if(q == 3^8-1, print("Degree-four prime above 2: ", [q, roots[i], quarticprime(field, candidate, V)]));
  );
  print([q, orders]);
}

census() = {
  print("q, followed by [scalar root, ordinary class order, positive ray class order]");
  for(q = 2, 30, checkheight(q));
  checkheight(3^8-1);
  print("Census complete.");
}

iferr(census(), E, print("Census failed: ", E); quit(1));
quit(0);
