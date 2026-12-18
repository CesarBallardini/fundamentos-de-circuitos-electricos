function problema_8_64()
  % Problema 8.64 (Alexander y Sadiku, 3.ª ed., sección 8.8): ecuación de un filtro con seguidor.
  R1 = 2;  R2 = 1;  Cx = 0.5;  Cy = 1;
  a2 = R1 * R2 * Cx * Cy;
  a1 = (R1 + R2) * Cy / a2;
  a0 = 1 / a2;
  if a0 == 1
    derecha = 'v_s';
  else
    derecha = [numero(a0) 'v_s'];
  end
  imprimir({'ecuación', edo('v_o', a1, a0, derecha)});
end

function imprimir(r)
  % Imprime cada magnitud de la lista {clave, valor}: «nombre = valor unidad».
  for k = 1:size(r, 1)
    clave = r{k, 1};
    valor = r{k, 2};
    nombre = clave;
    unidad = '';
    j = strfind(clave, ' [');
    if ~isempty(j) && clave(end) == ']'
      nombre = clave(1:j(1) - 1);
      unidad = clave(j(1) + 2:end - 1);
    end
    if ischar(valor)
      texto = valor;
    else
      texto = strjoin(arrayfun(@(x) sprintf('%.6g', x), valor, 'UniformOutput', false), ', ');
    end
    printf('%s\n', deblank([nombre ' = ' texto ' ' unidad]));
  end
end

function texto = suma(terminos, tolerancia)
  % Suma KaTeX de términos {coeficiente, factor}; el coeficiente 1 se omite delante de un factor.
  % Se omiten los términos menores que tolerancia*(el mayor); con tolerancia 0, sólo los nulos.
  mayor = 0;
  for k = 1:size(terminos, 1)
    mayor = max(mayor, abs(terminos{k, 1}));
  end
  texto = '';
  for k = 1:size(terminos, 1)
    c = terminos{k, 1};
    factor = terminos{k, 2};
    if abs(c) <= tolerancia * mayor || c == 0
      continue
    end
    modulo = numero(abs(c));
    if isempty(factor)
      cuerpo = modulo;
    elseif strcmp(modulo, '1')
      cuerpo = factor;
    else
      cuerpo = [modulo factor];
    end
    if isempty(texto) && c < 0
      texto = ['-' cuerpo];
    elseif isempty(texto)
      texto = cuerpo;
    elseif c < 0
      texto = [texto ' - ' cuerpo];
    else
      texto = [texto ' + ' cuerpo];
    end
  end
  if isempty(texto)
    texto = '0';
  end
end

function texto = numero(x)
  % Número con 4 cifras significativas, apto para una fórmula KaTeX (potencias de 10 como «\times 10^{n}»).
  if abs(x) < 1e-12
    texto = '0';
    return
  end
  texto = sprintf('%.4g', x);
  k = find(texto == 'e', 1);
  if ~isempty(k)
    texto = [texto(1:k - 1) '\times 10^{' sprintf('%d', str2double(texto(k + 1:end))) '}'];
  end
end

function texto = edo(variable, a1, a0, derecha)
  % Ecuación diferencial d^2x/dt^2 + a1*dx/dt + a0*x = derecha, en KaTeX y entre signos de dólar.
  terminos = {1, ['\frac{d^2' variable '}{dt^2}']; a1, ['\frac{d' variable '}{dt}']; a0, variable};
  texto = ['$' suma(terminos, 0) ' = ' derecha '$'];
end
