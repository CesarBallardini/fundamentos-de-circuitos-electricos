function ejemplo_10_6()
  % Ejemplo 10.6 (Alexander y Sadiku, 3.ª ed., sección 10.4, pp. 422–424): superposición con tres frecuencias.
  % Superposición con una fuente por vez; los fasores de frecuencias distintas no se suman.
  % Respuesta del libro: vo = −1 + 2.498 cos(2t − 30.79°) + 2.33 sen(5t + 10°) V (errata: V3 = 2.328∠−77.91° V,
  % es decir 2.328 sen(5t + 12.09°) V).
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  v1 = -5 / (4 + 1) * 1;                      % cd: 1 A de B hacia A por el resistor de 1 Ω
  w2 = 2;                                     % rad/s
  ZB = par(1/(1i*w2*0.1), 4);                 % el capacitor en paralelo con 4 Ω
  V2 = 10 / (1i*w2*2 + 1 + ZB) * 1;
  w3 = 5;                                     % rad/s
  Z1 = par(1/(1i*w3*0.1), 4);
  VA = -2i * par(1i*w3*2, 1 + Z1);            % 2 sen 5t A = 2∠-90° A
  V3 = VA / (1 + Z1) * 1;
  printf('v1 = %.6g V\n', v1);
  printf('V2 = %.6g%+.6gi V\n', partes(V2));
  printf('V3 = %.6g%+.6gi V\n', partes(V3));
  printf('vo(t) = %s V\n', senoide([V2, V3], [w2, w3], v1));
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
