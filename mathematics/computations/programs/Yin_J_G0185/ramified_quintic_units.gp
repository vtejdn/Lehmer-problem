\\ Verify the explicit positive unit basis for the quintic field at q=2.
\\ Run from the repository root with GP 2.17.4 or compatible GP.

checkunits() = {
  my(f = x^5-2*((x+1)^5-x^5), field = bnfinit(f,1), a = Mod(x,f));
  my(U = 3+11*a+11*a^2-a^3, W = -45-297*a-648*a^2-464*a^3+44*a^4);
  my(V = a*(a+1), epsilon = 1+5*V+5*V^2);
  if(field.index != 1 || field.r1 != 1 || bnfcertify(field) != 1, error("uncertified maximal order or signature"));
  if(nfeltnorm(field,U) != 1 || nfeltnorm(field,W) != 1, error("invalid unit norm"));
  my(logs = matconcat([bnfisunit(field,U),bnfisunit(field,W)]));
  if(matsize(logs) != [3,2], error("invalid unit coordinates"));
  my(index = abs(matdet(logs[1..2,])));
  if(index != 1 || U^2 != epsilon*W, error("unit basis or natural unit identity failed"));
  print("[power order index, index modulo torsion, absolute norms] = ", [field.index,index,nfeltnorm(field,U),nfeltnorm(field,W)]);
  print("Positive unit basis verified.");
}

iferr(checkunits(), E, print("Unit check failed: ", E); quit(1));
quit(0);
