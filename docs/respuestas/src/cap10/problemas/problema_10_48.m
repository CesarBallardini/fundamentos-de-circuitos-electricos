function problema_10_48()
  % Problema 10.48 (Alexander y Sadiku, 3.ª ed., sección 10.4): tres fuentes y análisis nodal.
  % Superposición: continua, w = 2000 y w = 4000 rad/s; io en mA.
  io_cc = 24 / (100 + 80 + 60);               % continua: capacitor abierto, inductor en corto
  Io2000 = corriente(2000, 50, 0) * 1e3;      % sólo la fuente de 50 cos 2000t V
  Io4000 = corriente(4000, 0, -2i) * 1e3;     % sólo la de 2 sen 4000t A = 2∠-90° A
  printf('io(t) = %s mA\n', senoide([Io2000 Io4000], [2000 4000], io_cc*1e3));
end

function io = corriente(w, v1, i1)
  % io con la fuente de tensión v1 (entre S y L) y la de corriente i1 (hacia L), a la pulsación w.
  YC = 1i*w*20e-6; YL = 1/(1i*w*40e-3);
  A = [YC + YL,  -YL,               -YC;    % supernodo S-L: incógnitas [VL; VM; VT]
       -YL,      YL + 1/80 + 1/60,  -1/80;  % nodo M
       -YC,      -1/80,             YC + 1/80 + 1/100];   % nodo T
  x = A \ [i1 - YC*v1; 0; YC*v1];
  io = -x(3) / 100;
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
