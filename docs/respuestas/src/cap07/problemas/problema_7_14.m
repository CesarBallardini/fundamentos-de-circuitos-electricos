function problema_7_14()
  % Problema 7.14 (Alexander y Sadiku, 3.ª ed., sección 7.3): constante de tiempo de un RL.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  RTh = par([40e3 + 20e3, 10e3 + 30e3]);
  printf('RTh = %.6g kΩ\n', RTh / 1e3);
  printf('τ = %.6g µs\n', 5e-3 / RTh * 1e6);
end
