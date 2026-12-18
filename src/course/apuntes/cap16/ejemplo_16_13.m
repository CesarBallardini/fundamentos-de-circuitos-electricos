function ejemplo_16_13()
  % Ejemplo 16.13 (Alexander y Sadiku, 3.ª ed., sección 16.6, p. 739): estabilidad con una fuente controlada.
  % Det de lazos por (sC)^2: (sRC + 1)^2 - (k sC + 1) = s (R^2 C^2 s + 2RC - kC). Datos supuestos: R = 1, C = 1.
  % Respuesta del libro: p = (k - 2R)/(R^2 C), estable si k < 2R.
  R = 1; Cap = 1;                      % datos supuestos
  printf('polo, k de 1 Ω = %.6g 1/s\n', polo(1, R, Cap));
  printf('polo, k de 3 Ω = %.6g 1/s\n', polo(3, R, Cap));
  printf('k límite = %.6g Ω\n', 2 * R);
end

function p = polo(k, R, Cap)
  % El polo: la raíz de (sRC + 1)^2 - (k sC + 1), sin la raíz en s = 0.
  q = conv([R * Cap, 1], [R * Cap, 1]) - [0, k * Cap, 1];   % [R^2 C^2, 2RC - kC, 0]
  p = -q(2) / q(1);
end
