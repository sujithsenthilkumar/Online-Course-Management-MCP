
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastmcp import FastMCP

# --------------------------------
# 1. Create FastAPI and MCP Server
# --------------------------------

app = FastAPI(title="Online Course Management API")

mcp = FastMCP("Online Course Management")


# --------------------------------
# 2. Course Data (Python List)
# --------------------------------

courses = []


# --------------------------------
# 3. Pydantic Model
# --------------------------------

class Course(BaseModel):
    course_id: str = Field(min_length=1)
    course_name: str = Field(min_length=2)
    duration: str = Field(min_length=1)
    fee: float = Field(gt=0)


class FeeUpdate(BaseModel):
    fee: float = Field(gt=0)


# --------------------------------
# 4. Python Functions
# --------------------------------

def add_course(course: Course):
    for item in courses:
        if item["course_id"] == course.course_id:
            return "Error: Course ID already exists."

    courses.append(course.model_dump())

    return f"Course {course.course_name} added successfully."


def view_all_courses():
    if not courses:
        return "No courses available."

    return courses


def search_course(course_id: str):
    for item in courses:
        if item["course_id"] == course_id:
            return item

    return "Error: Course not found."


def update_course_fee(course_id: str, fee: float):
    if fee <= 0:
        return "Error: Fee must be greater than zero."

    for item in courses:
        if item["course_id"] == course_id:
            item["fee"] = fee
            return f"Fee updated successfully for {course_id}."

    return "Error: Course not found."


def delete_course(course_id: str):
    for item in courses:
        if item["course_id"] == course_id:
            courses.remove(item)
            return f"Course {course_id} deleted successfully."

    return "Error: Course not found."


# --------------------------------
# 5. FastAPI REST Endpoints
# --------------------------------

@app.post("/courses")
def create_course(course: Course):
    result = add_course(course)

    if result.startswith("Error"):
        raise HTTPException(status_code=409, detail=result)

    return {"message": result}


@app.get("/courses")
def get_courses():
    return view_all_courses()


@app.get("/courses/{course_id}")
def get_course(course_id: str):
    result = search_course(course_id)

    if isinstance(result, str):
        raise HTTPException(status_code=404, detail=result)

    return result


@app.put("/courses/{course_id}")
def change_course_fee(course_id: str, data: FeeUpdate):
    result = update_course_fee(course_id, data.fee)

    if result.startswith("Error"):
        status = 404 if "not found" in result else 400
        raise HTTPException(status_code=status, detail=result)

    return {"message": result}


@app.delete("/courses/{course_id}")
def remove_course(course_id: str):
    result = delete_course(course_id)

    if result.startswith("Error"):
        raise HTTPException(status_code=404, detail=result)

    return {"message": result}


# --------------------------------
# 6. MCP Tools for Claude
# --------------------------------

@mcp.tool()
def mcp_add_course(
    course_id: str,
    course_name: str,
    duration: str,
    fee: float
) -> str:
    """Add a new course with its ID, name, duration and fee."""

    try:
        course = Course(
            course_id=course_id,
            course_name=course_name,
            duration=duration,
            fee=fee
        )
    except Exception as e:
        return f"Validation error: {e}"

    return add_course(course)


@mcp.tool()
def mcp_view_all_courses():
    """View all available courses."""

    return view_all_courses()


@mcp.tool()
def mcp_search_course(course_id: str):
    """Search for a course using its Course ID."""

    return search_course(course_id)


@mcp.tool()
def mcp_update_course_fee(course_id: str, fee: float):
    """Update the fee of an existing course."""

    return update_course_fee(course_id, fee)


@mcp.tool()
def mcp_delete_course(course_id: str):
    """Delete a course using its Course ID."""

    return delete_course(course_id)


# --------------------------------
# 7. Start MCP Server
# --------------------------------

if __name__ == "__main__":
    mcp.run()
