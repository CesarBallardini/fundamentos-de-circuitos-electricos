function problema_10_62()
  % Problema 10.62 (Alexander y Sadiku, 3.ª ed., sección 10.6): Thevenin visto por una carga y su tensión.
  % Incógnitas [VA; VB; Io]; el mismo sistema da Vth y, con 1 A de prueba, Zth.
  w = 1;                                      % rad/s
  YA = 1/(-4i) + 1/(2i);                      % 1/4 F y 2 H desde A
  A = [YA,       -1/(2i),            2;       % nodo A (sale 3 Io, entra Io)
       -1/(2i),  1/(2i) + 1/(-8i),  -3;       % nodo B (entra 3 Io)
       1/4,      0,                  1];      % Io = (12 - VA)/4
  x = A \ [0; 0; 12/4];                       % sin carga
  Vth = x(2);
  x = A \ [0; 1; 0];                          % fuente anulada y 1 A en B
  Zth = x(2);
  Vo = Vth * 2 / (2 + Zth);
  printf('Zth = %.6g%+.6gj Ω\n', partes(Zth));
  printf('Vth = %.6g%+.6gj V\n', partes(Vth));
  printf('vo(t) = %s V\n', senoide(Vo, w, 0));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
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
