function problema_9_6()
  % Problema 9.6 (Alexander y Sadiku, 3.ª ed., sección 9.2): cuál se adelanta en tres pares de senoides.
  % Todas en coseno con amplitud positiva; el ángulo de x1/x2, en (-180°, 180°], es el adelanto de x1.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  [ra, da] = adelanto('i', fasor(4, 50 - 90), 'v', fasor(10, -60));
  [rb, db] = adelanto('v2', -20, 'v1', fasor(4, 10));
  X = 13 - 5j;   % 13 cos 2t + 5 sen 2t
  [rc, dc] = adelanto('y', fasor(15, -11.8), 'x', X);
  printf('a) relación = %s\n', ra);
  printf('a) desfase = %.6g °\n', da);
  printf('b) relación = %s\n', rb);
  printf('b) desfase = %.6g °\n', db);
  printf('c) x(t) = %s\n', senoide(X, 2));
  printf('c) relación = %s\n', rc);
  printf('c) desfase = %.6g °\n', dc);
end

function texto = senoide(fasor, omega)
  % La senoide Re{fasor e^(j omega t)} en KaTeX, con 4 cifras: '$15.62\cos(50t - 9.806^\circ)$'.
  % omega = [] deja la pulsación como omega t; una amplitud de 1 no se escribe.
  fase = angle(fasor) * 180 / pi;
  if fase <= -180 + 1e-9
    fase = 180;   % el ángulo va en (-180°, 180°]
  end
  if isempty(omega)
    argumento = '\omega t';
  elseif omega == 1
    argumento = 't';
  elseif omega >= 1e4 && mod(log10(omega), 1) == 0
    argumento = sprintf('10^{%d}t', round(log10(omega)));
  else
    argumento = sprintf('%.4gt', omega);
  end
  fase = round(fase * 1e10) / 1e10;
  if abs(fase) >= 1e-9
    signos = '-+';
    argumento = sprintf('%s %s %.4g^\\circ', argumento, signos((fase > 0) + 1), abs(fase));
  end
  amplitud = sprintf('%.4g', abs(fasor));
  if strcmp(amplitud, '1')
    amplitud = '';
  end
  texto = sprintf('$%s\\cos(%s)$', amplitud, argumento);
end

function [relacion, desfase] = adelanto(nombre1, x1, nombre2, x2)
  % Relación y desfase en grados entre dos senoides por sus fasores: el ángulo de x1/x2, en (-180°, 180°].
  angulo = angle(x1 / x2) * 180 / pi;
  if angulo > 0
    relacion = [nombre1 ' se adelanta a ' nombre2];
    desfase = angulo;
  else
    relacion = [nombre1 ' se atrasa de ' nombre2];
    desfase = -angulo;
  end
end
