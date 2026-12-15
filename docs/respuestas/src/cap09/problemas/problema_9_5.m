function problema_9_5()
  % Problema 9.5 (Alexander y Sadiku, 3.ª ed., sección 9.2): desfase entre una senoide en seno y otra en coseno.
  % v1 en coseno: 20 cos(wt - 30°); el ángulo de V1/V2 es el adelanto de v1 sobre v2.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  V1 = fasor(20, 60 - 90);   % sen x = cos(x - 90°)
  V2 = fasor(60, -10);
  desfase = angle(V1 / V2) * 180 / pi;   % lo que v1 adelanta a v2
  if desfase > 0
    relacion = 'v1 se adelanta a v2';
  else
    relacion = 'v1 se atrasa de v2';
  end
  printf('v1 = %s V\n', senoide(V1, []));
  printf('relación = %s\n', relacion);
  printf('desfase = %.6g °\n', abs(desfase));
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
