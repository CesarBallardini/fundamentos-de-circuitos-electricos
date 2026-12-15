function problema_10_88()
  % Problema 10.88 (Alexander y Sadiku, 3.ª ed., sección 10.8): dos fuentes controladas que acoplan dos partes.
  % Incógnitas [VB; VC; Io] (w = 4 rad/s).
  w = 4;                                      % rad/s
  Zs = 4 + 1/(1i*w*20e-3);                    % 4 - j12.5 Ω
  ZL = 1i*w*2;                                % j8 Ω
  ZC = 1/(1i*w*25e-3);                        % -j10 Ω
  A = [1/10 + 1/ZL,  -1/ZL,          4;       % nodo B (sale 4 Io)
       -1/ZL,        1/ZL + 1/ZC,    0;       % nodo C
       0,            0.5/Zs,         1];      % Io = (6 - 0.5 VC)/Zs
  x = A \ [0; 0; 6/Zs];
  Vo = x(2);
  Io = x(3);
  printf('vo(t) = %s V\n', senoide(Vo, w, 0));
  printf('io(t) = %s A\n', senoide(Io, w, 0));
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
