function problema_9_76()
  % Problema 9.76 (Alexander y Sadiku, 3.ª ed., sección 9.8): adelanto o atraso en tres pares de senoides.
  % Todo en coseno con amplitud positiva; el ángulo de V1/V2 es el adelanto de v1.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  [ra, da] = adelanto(fasor(10, -20), fasor(8, -90));   % sen x = cos(x - 90°)
  [rb, db] = adelanto(fasor(19, 90), fasor(6, -90));
  [rc, dc] = adelanto(fasor(-4, 0), fasor(15, -90));
  printf('a) relación = %s\n', ra);
  printf('a) desfase = %.6g °\n', da);
  printf('b) relación = %s\n', rb);
  printf('b) desfase = %.6g °\n', db);
  printf('c) relación = %s\n', rc);
  printf('c) desfase = %.6g °\n', dc);
end

function [relacion, desfase] = adelanto(x1, x2)
  % Relación entre v1 y v2 (fasores x1 y x2) y el desfase en grados: el ángulo de x1/x2, en (-180°, 180°].
  angulo = angle(x1 / x2) * 180 / pi;
  if abs(angulo) < 1e-9
    relacion = 'v1 y v2 en fase'; desfase = 0;
  elseif abs(abs(angulo) - 180) < 1e-9
    relacion = 'v1 y v2 en oposición'; desfase = 180;
  elseif angulo > 0
    relacion = 'v1 se adelanta a v2'; desfase = angulo;
  else
    relacion = 'v1 se atrasa de v2'; desfase = -angulo;
  end
end
