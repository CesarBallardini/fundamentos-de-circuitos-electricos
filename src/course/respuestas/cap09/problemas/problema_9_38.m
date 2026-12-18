function problema_9_38()
  % Problema 9.38 (Alexander y Sadiku, 3.ª ed., sección 9.5): dos circuitos con una fuente cada uno.
  % a) V = Is (4 || -j2) e i = V/4; b) i = 50/(4 - j3) y v por divisor de tensión.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  wa = 3; wb = 4;
  Va = fasor(10, 45) * par([4, 1 / (1j * wa / 6)]);
  Ib = 50 / (4 + 1 / (1j * wb / 12));
  Vb = 50 * (1j * wb * 3) / (8 + 1j * wb * 3);
  printf('a) i(t) = %s A\n', senoide(Va / 4, wa));
  printf('a) v(t) = %s V\n', senoide(Va, wa));
  printf('b) i(t) = %s A\n', senoide(Ib, wb));
  printf('b) v(t) = %s V\n', senoide(Vb, wb));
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
