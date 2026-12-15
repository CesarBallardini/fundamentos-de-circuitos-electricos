function problema_7_15()
  % Problema 7.15 (Alexander y Sadiku, 3.ª ed., sección 7.3): constantes de tiempo de dos redes RL.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  Ra = 12 + par([10, 40]);
  Rb = 8 + par([40, 160]);
  printf('a) τ = %.6g s\n', 5 / Ra);
  printf('b) τ = %.6g ms\n', 20e-3 / Rb * 1e3);
end
