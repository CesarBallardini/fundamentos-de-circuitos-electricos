function problema_9_2()
  % Problema 9.2 (Alexander y Sadiku, 3.ª ed., sección 9.2): datos de una corriente senoidal.
  % f = omega/(2 pi); en t = 2 ms el argumento es pi rad - 25° = 155°.
  Im = 8; omega = 500 * pi; fase = -25;   % is(t) = Im cos(omega t + fase)
  printf('a) Im = %.6g A\n', Im);
  printf('b) ω = %.6g rad/s\n', omega);
  printf('c) f = %.6g Hz\n', omega / (2 * pi));
  printf('d) is(2 ms) = %.6g A\n', Im * cos(omega * 2e-3 + fase * pi / 180));
end
