function problema_de_practica_4_15()
  % Problema de práctica 4.15 (Alexander y Sadiku, 3.ª ed., sección 4.9, p. 155): barrido de la carga con 2 kΩ.
  % Fuente de 1 V con 2 kΩ en serie; RL de 100 Ω a 5 kΩ cada 100 Ω, p = RL·(1/(2 kΩ + RL))².
  % Respuesta del libro: 125 µW.
  rl = 100:100:5000;
  p = rl .* (1 ./ (2e3 + rl)).^2;
  [pmax, k] = max(p);
  printf('RL de máxima potencia = %.6g kΩ\n', rl(k) / 1e3);
  printf('p máx = %.6g µW\n', pmax * 1e6);
  printf('p con 1 kΩ = %.6g µW\n', p(rl == 1000) * 1e6);
  printf('p con 4 kΩ = %.6g µW\n', p(rl == 4000) * 1e6);
end
