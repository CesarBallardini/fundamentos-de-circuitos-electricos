function problema_de_practica_2_13()
  % Problema de práctica 2.13 (Alexander y Sadiku, 3.ª ed., sección 2.6, p. 52): divisor de corriente y potencias.
  % Figura 2.45: 10 mA en 5k || 20k || (1k + 3k); v1 por el divisor de tensión de la rama serie.
  % Respuesta del libro: a) 15 V, 20 V; b) 75 mW, 20 mW; c) 200 mW.
  paralelo = @(r) 1 / sum(1 ./ r);
  i_s = 10e-3;   % A
  v2 = i_s * paralelo([5e3, 20e3, 1e3 + 3e3]);
  v1 = v2 * 3e3 / (1e3 + 3e3);
  printf('a) v1 = %.6g V\n', v1);
  printf('a) v2 = %.6g V\n', v2);
  printf('b) p 3 kΩ = %.6g mW\n', v1^2 / 3e3 * 1e3);
  printf('b) p 20 kΩ = %.6g mW\n', v2^2 / 20e3 * 1e3);
  printf('c) p fuente = %.6g mW\n', v2 * i_s * 1e3);
end
