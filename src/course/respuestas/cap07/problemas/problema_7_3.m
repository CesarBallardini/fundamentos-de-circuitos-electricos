function problema_7_3()
  % Problema 7.3 (Alexander y Sadiku, 3.ª ed., sección 7.2): constante de tiempo de un RC con cuatro resistores.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  RTh = 10e3 + par([40e3, 20e3 + 30e3]);
  tau = RTh * 100e-12;
  printf('RTh = %.6g kΩ\n', RTh / 1e3);
  printf('τ = %.6g µs\n', tau * 1e6);
end
