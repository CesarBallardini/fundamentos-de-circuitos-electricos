function problema_10_47()
  % Problema 10.47 (Alexander y Sadiku, 3.ª ed., sección 10.4): tres fuentes con una de cd entre dos nodos.
  % Superposición: continua, w = 1 rad/s y w = 3 rad/s; se suman en el tiempo.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  io_cc = 24 / (2 + 4);                       % continua: el capacitor abierto
  V1 = pol(10, -120);                         % 10 sen(t - 30°) = 10 cos(t - 120°)
  Zs1 = 1 + 1/(1i*1/6); Zc1 = 4 + 1i*1*2;     % w = 1: 1 - j6 Ω y 4 + j2 Ω
  VA1 = (V1/Zs1) / (1/Zs1 + 1/2 + 1/Zc1);
  Io1 = VA1 / Zc1;
  Zs3 = 1 + 1/(1i*3/6); Zc3 = 4 + 1i*3*2;     % w = 3: 1 - j2 Ω y 4 + j6 Ω
  VA3 = 2 / (1/Zs3 + 1/2 + 1/Zc3);
  Io3 = VA3 / Zc3;
  printf('io(t) = %s A\n', senoide([Io1 Io3], [1 3], io_cc));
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
