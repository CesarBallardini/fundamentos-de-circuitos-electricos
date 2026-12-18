function problema_10_46()
  % Problema 10.46 (Alexander y Sadiku, 3.ª ed., sección 10.4): tres fuentes: dos de ca y una de cd.
  % Superposición: continua, w = 3 rad/s y w = 2 rad/s; se suman en el tiempo.
  vo_cc = 10;                                 % continua: el inductor une A con la fuente de 10 V
  ZC3 = 1/(1i*3/12); ZL3 = 1i*3*2;            % -j4 Ω y j6 Ω
  Vo3 = (12/6) / (1/6 + 1/ZC3 + 1/ZL3);       % sólo la fuente de 12 cos 3t V
  ZC2 = 1/(1i*2/12); ZL2 = 1i*2*2;            % -j6 Ω y j4 Ω
  Vo2 = -4i / (1/6 + 1/ZC2 + 1/ZL2);          % sólo la de 4 sen 2t A = 4∠-90° A
  printf('vo(t) = %s V\n', senoide([Vo3 Vo2], [3 2], vo_cc));
end

function texto = senoide(X, w, constante)
  % La función del tiempo constante + suma de |X| cos(w t + angulo de X), en KaTeX, entre signos de dólar.
  % X: fasores (valor pico, referencia coseno); w: sus pulsaciones en rad/s.
  terminos = {};
  if abs(constante) > 1e-12
    terminos{end + 1} = numero(constante);
  end
  for k = 1:numel(X)
    if abs(X(k)) > 1e-12
      terminos{end + 1} = coseno(X(k), w(k));
    end
  end
  texto = ['$' strjoin(terminos, ' + ') '$'];
end

function texto = coseno(X, w)
  % El término |X| cos(w t + angulo de X) en KaTeX.
  if w == 1
    variable = 't';
  elseif w >= 1e4 && log10(w) == round(log10(w))
    variable = sprintf('10^{%d}t', round(log10(w)));
  else
    variable = [numero(w) 't'];
  end
  fase = angle(X) * 180 / pi;
  if fase <= -180 + 1e-9
    fase = 180;                         % el ángulo en (-180°, 180°]
  else
    fase = round(fase * 1e10) / 1e10;
  end
  if abs(fase) >= 1e-9
    signo = '+';
    if fase < 0
      signo = '-';
    end
    variable = sprintf('%s %s %s^\\circ', variable, signo, numero(abs(fase)));
  end
  amplitud = numero(abs(X));
  if strcmp(amplitud, '1')
    amplitud = '';
  end
  texto = sprintf('%s\\cos(%s)', amplitud, variable);
end

function texto = numero(x)
  % x con 4 cifras significativas, como lo escribe KaTeX (una potencia de 10 como «×10^n»).
  if abs(x) < 1e-12
    texto = '0';
    return
  end
  texto = sprintf('%.4g', x);
  k = strfind(texto, 'e');
  if ~isempty(k)
    texto = sprintf('%s\\times 10^{%d}', texto(1:k - 1), str2double(texto(k + 1:end)));
  end
end
