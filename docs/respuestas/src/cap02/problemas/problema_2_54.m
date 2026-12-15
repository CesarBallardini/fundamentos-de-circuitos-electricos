function problema_2_54()
  % Problema 2.54 (Alexander y Sadiku, 3.ª ed., sección 2.7): resistencias de entrada de dos pares de terminales.
  % Con el otro par abierto, el 60 Ω (o el 50 Ω) no conduce: serie-paralelo (figura 2.118).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  printf('a) Rab = %.6g Ω\n', 50 + par([100, 150 + 100 + 150]));
  printf('b) Rcd = %.6g Ω\n', 60 + par([100, 150 + 100 + 150]));
end
