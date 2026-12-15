function problema_9_23()
  % Problema 9.23 (Alexander y Sadiku, 3.ª ed., sección 9.3): dos sumas de senoides.
  % Suma de fasores; sen(wt + 45°) tiene fasor 1∠-45°.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  printf('a) v = %s V\n', senoide(fasor(50, 30) + fasor(30, -90), []));
  printf('b) i = %s A\n', senoide(fasor(15, 45) - fasor(10, 45 - 90), []));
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
