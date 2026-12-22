function problema_de_practica_2_3()
  % Problema de práctica 2.3 (Alexander y Sadiku, 3.ª ed., sección 2.2, p. 35): corriente y resistencia desde la potencia.
  % v = 10 cos t V, p = 20 cos^2 t mW: i = p/v y R = v/i en varios instantes con cos t distinto de cero.
  % Respuesta del libro: i = 2 cos t mA, R = 5 kΩ.
  t = [0, 0.4, 1, 2.5, 4];        % s
  v = 10 * cos(t);                % V
  p = 20e-3 * cos(t).^2;          % W
  i = p ./ v;                     % A
  amplitud = i ./ cos(t);         % A: el factor que multiplica a cos t
  r = v ./ i;                     % Ω
  printf('amplitud de i = %.6g mA\n', amplitud(1) * 1e3);
  printf('R = %.6g kΩ\n', r(1) / 1e3);
end
