function problema_8_74()
  % Problema 8.74 (Alexander y Sadiku, 3.ª ed., sección 8.10): dual de un circuito resistivo de tres mallas.
  mallas = {'V', 9, '1', '0'; 'R', 2, '1', '0'; 'R', 6, '1', '2'; 'R', 4, '2', '0'; 'R', 1, '2', '3'; 'I', -3, '3', '0'};
  g = [2 + 6, -6; -6, 6 + 4 + 1];
  v3 = -3;
  v = g \ [9; 0 + 1 * v3];
  imprimir({'dual', describir(dual(mallas)); 'v1 = i1 [V o A]', v(1); 'v2 = i2 [V o A]', v(2); ...
            'v3 = i3 [V o A]', v3});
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

function d = dual(mallas)
  % El circuito dual: un nodo por malla (el exterior es la referencia 0) y cada elemento por su dual.
  % Cada fila de mallas es {tipo, valor, malla a, malla b}. R -> 1/R, L -> C y C -> L con el mismo número;
  % una fuente de tensión que sube en la malla a pasa a ser una fuente de corriente que entra en el nodo a
  % {'I', valor, desde, hacia}; una fuente de corriente en el sentido de la malla a, una fuente de tensión con
  % + en el nodo a {'V', valor, mas, menos}.
  d = mallas;
  for k = 1:size(mallas, 1)
    clase = mallas{k, 1};
    if clase == 'R'
      d{k, 2} = 1 / mallas{k, 2};
    elseif clase == 'V'
      d(k, :) = {'I', mallas{k, 2}, mallas{k, 4}, mallas{k, 3}};
    elseif clase == 'I'
      d{k, 1} = 'V';
    elseif clase == 'L'
      d{k, 1} = 'C';
    else
      d{k, 1} = 'L';
    end
  end
end

function texto = describir(elementos)
  % Texto con los elementos de un circuito dado por nodos.
  partes = cell(1, size(elementos, 1));
  for k = 1:size(elementos, 1)
    [clase, cantidad, a, b] = elementos{k, :};
    unidades = {'R', 'Ω'; 'L', 'H'; 'C', 'F'; 'V', 'V'; 'I', 'A'};
    unidad = unidades{strcmp(unidades(:, 1), clase), 2};
    cantidad = [strrep(numero(cantidad), '-', '−') ' ' unidad];
    if clase == 'I'
      partes{k} = [cantidad ' del nodo ' a ' al ' b];
    elseif clase == 'V'
      partes{k} = [cantidad ' con + en ' a ' y − en ' b];
    else
      partes{k} = [cantidad ' entre ' a ' y ' b];
    end
  end
  texto = strjoin(partes, ', ');
end
