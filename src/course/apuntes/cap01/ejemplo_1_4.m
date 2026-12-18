function ejemplo_1_4()
  % Ejemplo 1.4 (Alexander y Sadiku, 3.ª ed., sección 1.5, p. 12): la tensión de una lámpara.
  % Δq = i Δt y v = Δw/Δq.
  % Respuesta del libro: v = 115 V.
  i = 2;        % A
  dt = 10;      % s
  dw = 2.3e3;   % J
  dq = i * dt;  % C
  printf('Δq = %.6g C\n', dq);
  printf('v = %.6g V\n', dw / dq);
end
