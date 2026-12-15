function problema_6_43()
  % Problema 6.43 (Alexander y Sadiku, 3.ª ed., sección 6.4): energía almacenada en un inductor.
  % 80 mH de 0 a 60 mA: w = L i^2/2.
  w = 0.5 * 80e-3 * 0.060^2;   % J
  printf('w = %.6g mJ\n', w * 1e3);
end
