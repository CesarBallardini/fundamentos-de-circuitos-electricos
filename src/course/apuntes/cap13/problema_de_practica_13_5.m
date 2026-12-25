function problema_de_practica_13_5()
  % Problema de práctica 13.5 (Alexander y Sadiku, 3.ª ed., sección 13.4, p. 572): la red Π de un transformador.
  % (13.48): LA = (L1 L2 - M^2)/(L2 - M), LB = (L1 L2 - M^2)/(L1 - M), LC = (L1 L2 - M^2)/M.
  % Respuesta del libro: LA = 18 H, LB = 4.5 H, LC = 18 H.
  L1 = 10; L2 = 4; M = 2;
  D = L1 * L2 - M^2;
  LA = D / (L2 - M); LB = D / (L1 - M); LC = D / M;
  par = @(a, b) a * b / (a + b);
  printf('L1 L2 − M² = %.6g H²\n', D);
  printf('LA = %.6g H\n', LA);
  printf('LB = %.6g H\n', LB);
  printf('LC = %.6g H\n', LC);
  printf('a-b con c-d abierto, bobinas = %.6g H\n', L1);
  printf('a-b con c-d abierto, red Π = %.6g H\n', par(LA, LC + LB));
  printf('a-b con c-d en cortocircuito, bobinas = %.6g H\n', L1 - M^2 / L2);
  printf('a-b con c-d en cortocircuito, red Π = %.6g H\n', par(LA, LC));
  printf('c-d con a-b en cortocircuito, bobinas = %.6g H\n', L2 - M^2 / L1);
  printf('c-d con a-b en cortocircuito, red Π = %.6g H\n', par(LB, LC));
end
