function problema_6_68()
  % Problema 6.68 (Alexander y Sadiku, 3.ª ed., sección 6.6): tiempo hasta la saturación de un integrador.
  % vo = -(1/RC) 10 t = -2t V llega a -12 V.
  pendiente = -10 / (50e3 * 100e-6);   % V/s
  printf('t saturación = %.6g s\n', -12 / pendiente);
end
