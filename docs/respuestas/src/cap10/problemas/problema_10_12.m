function problema_10_12()
  % Problema 10.12 (Alexander y Sadiku, 3.ª ed., sección 10.2): fuente controlada entre dos nodos.
  % Fasores con w = 10^3 rad/s; incógnitas [VA; VB; Io].
  w = 1e3;                                    % rad/s
  Is = -20i;                                  % 20 sen 1000t = 20 cos(1000t - 90°)
  ZC = 1/(1i*w*50e-6);                        % -j20 Ω
  ZL = 1i*w*10e-3;                            % j10 Ω
  A = [1/20 + 1/10,  -1/10,        2;         % nodo A (sale 2 Io)
       -1/10,        1/10 + 1/ZC, -1;         % nodo B (entra 2 Io, sale Io)
       0,            1/ZL,        -1];        % Io = VB/(j10)
  x = A \ [Is; 0; 0];
  Io = x(3);
  printf('Io = %.6g%+.6gi A\n', partes(Io));
  printf('io(t) = %s A\n', senoide(Io, w, 0));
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
