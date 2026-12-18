function problema_9_40()
  % Problema 9.40 (Alexander y Sadiku, 3.ª ed., sección 9.5): corriente de una fuente a tres frecuencias.
  % Z(omega) = j omega + 2 || 1/(j0.05 omega); io = 4/Z.
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  Z = @(w) 1j * w + par([2, 1 / (1j * w * 0.05)]);
  printf('a) io(t) = %s A\n', senoide(4 / Z(1), 1));
  printf('b) io(t) = %s A\n', senoide(4 / Z(5), 5));
  printf('c) io(t) = %s A\n', senoide(4 / Z(10), 10));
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
