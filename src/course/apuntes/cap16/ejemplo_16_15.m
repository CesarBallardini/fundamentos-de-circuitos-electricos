function ejemplo_16_15()
  % Ejemplo 16.15 (Alexander y Sadiku, 3.ª ed., sección 16.6, p. 741): síntesis de un filtro LC con carga.
  % RC = 1/3 y LC = 0.1: C = 1/(3R), L = 0.1/C.
  % Respuesta del libro: R = 5 ohm: C = 66.67 mF, L = 1.5 H; R = 1 ohm: C = 333.3 mF, L = 0.3 H.
  C5 = 1 / (3 * 5); C1 = 1 / (3 * 1);  % RC = 1/3, con R = 5 ohm y R = 1 ohm
  L5 = 0.1 / C5; L1 = 0.1 / C1;        % LC = 0.1
  printf('C con R de 5 Ω = %.6g mF\n', C5 * 1e3);
  printf('L con R de 5 Ω = %.6g H\n', L5);
  printf('C con R de 1 Ω = %.6g mF\n', C1 * 1e3);
  printf('L con R de 1 Ω = %.6g H\n', L1);
end
