function problema_2_82()
  % Problema 2.82 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): resistencias entre pares de terminales.
  % Los terminales libres no conducen: serie-paralelo entre los dos elegidos (figura 2.141).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  r_A2 = par([10, 10 + 40]);   % de A al terminal 2
  r_AB = par([10, 10 + 40]);   % de A a B
  printf('a) R12 = %.6g Ω\n', 80 + r_A2);
  printf('b) R13 = %.6g Ω\n', 80 + r_AB + 20);
  printf('c) R14 = %.6g Ω\n', 80 + 20);
end
