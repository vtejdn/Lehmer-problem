\\ Run with GP 2.17.4 or compatible GP. All output goes to standard output.

quotientlattice(field, modulus, scalar) = {
  my(ray = bnrinit(field, [modulus, [1]], 1));
  my(scalarclass = bnrisprincipal(ray, scalar, 0));
  return([ray, mathnf(matconcat([matdiagonal(ray.cyc), scalarclass]))]);
}

classcoordinates(quotient, candidate) = {
  return(quotient[2]^-1 * bnrisprincipal(quotient[1], candidate, 0));
}

rationalresidue(M, L, residue) = lift(chinese(Mod(1, M), Mod(residue, L)));

testroot(field, q, lambda) = {
  my(L = 2*q+1, M = q*(q+1), a = Mod(x, field.pol), V = a*(a+1));
  my(I = idealadd(field, L, 1+(2-lambda)*V));
  my(J = idealadd(field, L, 1+(1+lambda)*V));
  my(g = lift(znprimroot(L)), normg = rationalresidue(M, L, g));
  my(modulus = idealmul(field, V, J), quotient, coordinates);
  if(idealnorm(field, I) != L^2 || idealnorm(field, J) != L^2, error("unexpected ideal norm"));
  quotient = quotientlattice(field, modulus, normg);
  coordinates = classcoordinates(quotient, I);
  print([q, lambda, denominator(coordinates)]);
  if(denominator(coordinates) != 1, return());

  my(Z = 2*a+1, tcomp = 1/Mod(-1-lambda,L));
  if(idealnorm(field, Z) != L || 1+4*tcomp == 0, error("overlapping components"));
  my(k = lift((g-1)/(M*(1+4*tcomp))), scalar = 1+M*k*(1+4*V));
  quotient = quotientlattice(field, idealmul(field, modulus, Z), scalar);
  coordinates = classcoordinates(quotient, I);
  my(generator = classcoordinates(quotient, normg));
  print("third component [candidate, primitive residue, difference] orders: ",
        [denominator(coordinates), denominator(generator), denominator(coordinates-generator)]);

  my(previous = Mod(2,L), current = Mod(lambda,L), nexttrace, value, residueclass);
  for(v = 1, 9,
    if(v % 5,
      value = lift((2+current)/4);
      if(!value, error("zero endpoint"));
      residueclass = classcoordinates(quotient, rationalresidue(M, L, value));
      print("endpoint ", [lambda, v, value, kronecker(value,L), denominator(coordinates-residueclass)])
    );
    nexttrace = lambda*current-previous;
    previous = current;
    current = nexttrace;
  );
}

census() = {
  my(heights = [5,15,29,30]);
  print("[height, scalar root, order in the quotient ray group]");
  for(i = 1, #heights,
    my(q = heights[i], L = 2*q+1, field = bnfinit(x^5-q*((x+1)^5-x^5),1));
    if(!isprime(L) || L==5 || field.r1!=1 || bnfcertify(field)!=1, error("invalid or uncertified field"));
    for(lambda = 0, L-1, if((lambda^2-lambda-1)%L==0, testroot(field,q,lambda)));
  );
  print("Joint residue census complete.");
}

iferr(census(), E, print("Census failed: ", E); quit(1));
quit(0);
