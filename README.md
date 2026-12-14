# ReservaLab

Atividade prática de Desenvolvimento de Sistemas 1 — IFRS Campus Restinga.

Sistema de reservas de laboratórios com Django REST Framework, Next.js (App Router) e Tailwind CSS. O servidor Next.js acessa a API Django, sem necessidade de CORS.

## Requisitos

Python 3.10 ou superior (recomendado 3.12/3.13) e Node.js 22. As dependências foram escolhidas para compatibilidade com Python 3.12.

## Backend (Windows CMD)

```cmd
cd backend
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata laboratorios
python manage.py test reservas
python manage.py runserver
```

API: http://127.0.0.1:8000/api/ . Para utilizar o admin, execute `python manage.py createsuperuser`.

## Frontend (outro terminal, a partir da raiz)

```cmd
cd frontend
npm install
npm run dev
```

Acesse http://localhost:3000 . Para verificar a compilação, execute `npm run build`.

## Funcionalidades

- Listagem de quatro laboratórios, agenda agrupada por data e filtro por dia.
- Criação, edição e cancelamento de reservas com confirmação.
- Validação de datas passadas, horários invertidos e sobreposição de reservas no mesmo laboratório e data.
- Erros da API apresentados no formulário com preservação dos dados.
- Desafio extra: funcionamento entre 07:30 e 22:30, com testes automatizados.

## API

- GET `/api/laboratorios/` e `/api/laboratorios/{id}/`
- GET/POST `/api/reservas/`
- GET/PUT/PATCH/DELETE `/api/reservas/{id}/`
- Filtros: `/api/reservas/?laboratorio=1&data=AAAA-MM-DD`

## Verificação manual

Crie uma reserva futura das 08:00 às 10:00 e tente outra no mesmo laboratório das 09:30 às 11:00. A segunda deve ser recusada. Uma reserva das 10:00 às 11:00 deve ser aceita. Edite e cancele uma reserva pela agenda.
